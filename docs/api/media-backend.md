# Media Backend Plugins

**Entry point groups:** `opm.media.audio`, `opm.media.video`, `opm.media.web`
**Template:** `ovos_plugin_manager.templates.media`

A `MediaBackend` plugin plays one track on one player: a local process, a library, or a remote device. The media service (the host) calls its verbs. The plugin reports what the player does. The host owns all state and all bus messages.

```python
from ovos_plugin_manager.templates.media import AudioPlayerBackend, PlaybackEvent
```

The docstrings of the template are the full contract. This page gives the parts that a plugin author needs first.

---

## Verbs and events

| The host calls | The plugin implements | The plugin reports |
|---|---|---|
| `load_track(uri, metadata)` | `load_track` | nothing; the return value says if the load worked |
| `play()` | `play` | `TRACK_START` when the player confirms the start |
| `stop()` | `_stop` | `STOPPED`, or nothing when the status listener reports it |
| `pause()`, `resume()` | `pause`, `resume` | `PAUSED`, `RESUMED` when it observes them; both are optional |

The end of a track is `END_OF_MEDIA`, `STOPPED` or `ERROR`. `END_OF_MEDIA` and `ERROR` must carry the `uri` of the track. A callback that only sees "the player is idle" calls `report_track_end(uri, error)`, and the template selects the event.

---

## A stop before the start

A player can confirm a start after the host called `stop()`: a remote device that had no session yet, or a start event that was in flight. The template handles this case. A plugin keeps no state for it.

A **play** is what one `load_track()` or `play()` call asks for. `stop()` ends the current play. After `stop()`, and until the host calls `load_track()` or `play()` again:

1. The template forwards no `TRACK_START` to the host.
2. If the plugin reports a `TRACK_START`, the template calls `_stop()` again, on a helper thread.
3. `report_track_end()` reports `STOPPED` for that play.

One case is different. If `_stop()` returns False, or raises an exception, for a play that already reported `TRACK_START`, the stop did not take. No stop is pending, and a later `TRACK_START` is forwarded.

### Rules for a plugin

- Implement `_stop()`, `load_track()` and `play()` as methods of the class. The template counts the calls of the class methods. It does not count an attribute that is set on the instance.
- `_stop()` can be called a second time, from a thread that is not the thread of the host, and when nothing plays. It then returns False and reports nothing.
- Report `TRACK_START` only for the track that `load_track()` received. Do not report it for media that another application started.
- Do not keep a "stop is pending" flag for this case, and do not hide a late `TRACK_START`. Report what the player does.
- `_stop()` must not wait for a `load_track()` or `play()` call of the host.

### Timing

The next `load_track()` or `play()` call waits until the second `_stop()` returns, so a stop of the old play never lands on the new one. The wait is as long as `_stop()` takes. With a remote player that does not answer, that is the timeout of its stop command.

A `play()` that calls `super().play()` is one play. A `play()` that calls `self.load_track()` is two.

### Threads

Each backend instance has its own lock and its own count of plays. A slow `_stop()` of one backend does not delay another backend.

The host can call `stop()` on one thread while it calls `load_track()` or `play()` on another thread. `stop()` ends the play that is current when `stop()` begins. The template does not stop the play that the other thread opens.

If two threads of a player report the same late `TRACK_START` at the same time, the template can call `_stop()` one time for each report. The calls run one after the other.
