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

`name` is a class attribute. Give it the same value as the entry point name.
`load_media_providers` uses the entry point name as the key of a provider, and the OCP
pipeline uses that key as the `skill_id` of the results. When `name` is empty, the loader
writes the entry point name there.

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
station, and "pon la mesa" does not ask for media. The names from `known_names` can tell a
caller which request is for media.

For the provider:

- Give full names only. "Radio Sol" is a name; "Sol" also means "sun".
- Return `[]` for a language without names, and for a catalogue that is only known through
  a search, as for a streaming service. A catalogue in one language can give the same names
  for all languages, because a French request can name a Spanish station.
- The list has no maximum length, and it can hold the same name more than one time.

For the caller:

- The method can be slow, because it may read a file or the network. Call it outside a
  request.
- The method may raise. Catch the error, so that the other providers still give their names.
- Remove the duplicates.

The method gives no media type. A caller that needs one can use the provider that gave the name.

```python
class StationProvider(MediaProvider):
    name = "stations"

    def search(self, signals, lang="en-us", **context):
        title = (signals.title or "").lower()
        return [s for s in self.stations if title in s.work.title.lower()]

    def known_names(self, lang):
        return [s.work.title for s in self.stations]
```

### Served media types

The base class has no attribute for the media types that a provider serves. The OCP pipeline
reads an optional class attribute, `SERVED_MEDIA`, a set of `mediavocab.MediaType`. It also
accepts the names `media_types` and `supported_media_types`.

- With the attribute, the pipeline asks the provider only for those types, and for a request
  without a type.
- Without the attribute, the pipeline asks the provider for every type. For a request with a
  type, a result of this provider then gets 50 of 100 at most.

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
