# Media backends

<!-- agent-hint
covers: the MediaBackend template class, its verbs, events, the stop-before-start rule and threads
source: ovos_plugin_manager/templates/media.py
generated: no
verify: python3 docs/check_examples.py
see: media-provider.md, skills-and-streams.md
-->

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
| `load_track(uri, metadata)` | `load_track` | nothing; the return value says if the load worked. A player with no prepare step starts here and reports `TRACK_START` |
| `play()` | `play` | `TRACK_START` when the player confirms the start |
| `stop()` | `_stop` | `STOPPED`, or nothing when the status listener reports it |
| `pause()`, `resume()` | `pause`, `resume` | `PAUSED`, `RESUMED` when it observes them; both events are optional |

The plugin also implements `supported_uris()`, which returns the list of URI types that the player can open. All six methods, `supported_uris`, `load_track`, `play`, `_stop`, `pause` and `resume`, are abstract.

The end of a track is `END_OF_MEDIA`, `STOPPED` or `ERROR`. `END_OF_MEDIA` and `ERROR` must carry the `uri` of the track. A callback that only sees "the player is idle" calls `report_track_end(uri, error)`, and the template selects the event.

One `stop()` can end two tracks: the host loads a track while another plays, and stops before the player confirms the start. Each end of the play that `stop()` ended reports `STOPPED`, until the host opens the next play or a `TRACK_START` is forwarded. A late end that arrives after the host opened the next play reports `STOPPED` one time.

---

## A stop before the start

A player can confirm a start after the host called `stop()`: a remote device that had no session yet, or a start event that was in flight. The template handles this case. A plugin keeps no state for it.

A **play** is what one `load_track()` call asks for. `play()` continues that play. After `stop()` or after the play ended (`END_OF_MEDIA` or `ERROR`), `play()` asks for a new play. `stop()` ends the current play.

After `stop()` of a play whose start the player has not confirmed, the first `TRACK_START` that arrives before the next `load_track()` or `play()` and within 30 seconds is not forwarded: the template calls `_stop()` again on a helper thread, and the end of that play reports `STOPPED`.

The stop is then spent. A second `TRACK_START` is forwarded when the second `_stop()` has returned; one that arrives while that `_stop()` runs is not forwarded.

The 30 seconds start when `stop()` is called. A second `stop()` of the same play starts them again.

The 30 seconds are longer than the time that a remote player gives one request (10 seconds in pychromecast 14). A start request is not in flight for longer. A `TRACK_START` after that time is a start by another application, and the template forwards it.

In all other cases `TRACK_START` is forwarded:

- The play already reported `TRACK_START` before `stop()`. A start after that stop is not a late start, whatever `_stop()` returned.
- No play was asked for.

After `shutdown()`, a late `TRACK_START` is not forwarded, and `_stop()` is not called again.

If `_stop()` returns False, or raises an exception, the stop did not take, and the end of the track reports `END_OF_MEDIA` or `ERROR`. This does not apply when the helper stopped a late start of that play.

### Rules for a plugin

- Implement `_stop()`, `load_track()` and `play()` as instance methods of the class. The template counts the calls of the class methods. A verb that is set on the instance, or patched on the class after the class statement, is not counted. The template can then forward a late start, or stop a start that is not late. A `staticmethod` or `classmethod` verb raises `TypeError`.
- `_stop()` can be called a second time: from a thread that is not the thread of the host, when nothing plays, and while a first `_stop()` call runs. When nothing plays, it returns False and reports nothing.
- Report `TRACK_START` only when the player confirms the start. A plugin must not report it from `play()` before the confirmation: the play then counts as started, and the template forwards a late confirmation.
- Report `TRACK_START` only for the track that `load_track()` received. Do not report it for media that another application started.
- Do not keep a "stop is pending" flag for this case, and do not hide a late `TRACK_START`. Report what the player does.
- `_stop()` must not wait for a `load_track()` or `play()` call of the host.
- Write `load_track()` and `play()` as plain methods. The template wraps them, and `inspect.iscoroutinefunction()` is False for a wrapped `async def` verb.
- A `shutdown()` of the plugin calls `super().shutdown()`. Without that call, the template can call `_stop()` for a late start after the shutdown.
- `resume()` opens no play. After `stop()` of a play with no confirmed start, a `TRACK_START` that follows a `resume()` is a late start, and the template stops it.
- `load_track()` and `play()` must not call the public `stop()`. Call `_stop()`, or the start of that play is taken for a late start.
- Do not hold a lock of the plugin while you call `report()` or `report_track_end()`. The host can call `load_track()` or `play()` from the reporter, on the same thread. That call waits for a second `_stop()` that runs at that time, and the second `_stop()` can wait for the lock of the plugin. Change the state of the plugin with the lock held, release the lock, then report.
- `report()` logs an exception of the reporter of the host and does not raise it. A plugin needs no `try` around `report()` or `report_track_end()`.

### Timing

The next `load_track()` or `play()` call waits until the second `_stop()` returns. The wait is as long as `_stop()` takes. With a remote player that does not answer, that is the timeout of its stop command.

A `play()` that calls `super().play()` is one play. A `play()` that calls `self.load_track()` opens a second play.

### Threads

Each backend instance has its own lock and its own count of plays. A slow `_stop()` of one backend does not delay another backend.

The second `_stop()` runs on a daemon thread with the name `MediaBackend-late-stop`. `shutdown()` does not wait for it.

The host can call `stop()` on one thread while it calls `load_track()` or `play()` on another thread. `stop()` marks as stopped the play that is current when it begins. `_stop()` acts on what the player holds when it runs, so a host that opens a play at the same time can lose that play.

If two threads of a player report the same late `TRACK_START` at the same time, `_stop()` is called one time.

---
[← Media providers](media-provider.md) · [Home](../index.md) · [Next →](skills-and-streams.md)
