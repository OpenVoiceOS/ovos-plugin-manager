# Media Provider Plugins

**Entry point group:** `opm.media.provider`
**Template:** `ovos_plugin_manager.templates.media_provider`

`MediaProvider` plugins are the media *catalog/search* layer the OCP pipeline queries
in-process. They replace the old OCP search skills (`OVOSCommonPlaybackSkill` +
`@ocp_search`): instead of broadcasting `ovos.common_play.query` over the bus and waiting
for skills to answer, the pipeline loads providers in-process and calls `search()` directly.

---

## `MediaProvider` base class

```python
from ovos_plugin_manager.templates.media_provider import MediaProvider
```

The class attribute `name` is the stable name of the provider. It is the registry key,
and the `skill_id` of its results.

### Must implement

- `search(signals, lang="en-us", *, supported_playback_types=None, blocked_genres=None,
  region=None, session_id=None) -> List[Release]`: return candidate playables, each
  ranked with `Release.match_confidence` (`0.0`–`1.0`). Return `[]` for a request that
  the provider cannot serve: another media type, a blocked genre, no API key or no network.

### Can implement

- `known_names(lang) -> List[str]`: the full names in a fixed catalogue, such as stations
  or news feeds. The default is `[]`.
- `shutdown()`: release resources.

### Known names

In some languages the verb for "play" also means "put": "pon cadena ser" asks for a
station, and "pon la mesa" does not ask for media. A name from `known_names` tells the
pipeline which request is for media.

- Give full names only. "Radio Sol" is a name; "Sol" also means "sun".
- Return `[]` when the catalogue is only known through a search, as for a streaming service.
- The pipeline calls the method outside a request, on a thread of its own, and keeps the
  answer. The method may read a file or the network.

```python
class StationProvider(MediaProvider):
    name = "stations"

    def search(self, signals, lang="en-us", **context):
        return [s for s in self.stations if signals.title.lower() in s.work.title.lower()]

    def known_names(self, lang):
        return [s.work.title for s in self.stations]
```

---

## Discovery / loading helpers

```python
from ovos_plugin_manager.media_provider import (
    find_media_provider_plugins,   # {name: class}
    load_media_provider_plugin,    # name -> class
    load_media_providers,          # instantiate every enabled provider
)
```

Per-provider config lives under `mycroft.conf` → `media_providers` → `<name>`; a provider
is skipped when its config sets `"enabled": false`.

---

## Spec conformance

Implements **OVOS-OCP-1**. A `MediaProvider` returns `list[mediavocab.Release]`: many
candidate playables, where a metadata *resolver* returns a single best identity match.
Stream extraction is unchanged: `Release.uri` may be a `"{sei}//{uri}"` deferred stream resolved at playback
by the existing `opm.ocp.extractor` plugins.

> Note: `mediavocab.taxonomy.PlaybackType` (routing axis) is distinct from
> `ovos_utils.ocp.PlaybackType` (backend selector); the two are bridged in the
> pipeline/player, not in the provider.
