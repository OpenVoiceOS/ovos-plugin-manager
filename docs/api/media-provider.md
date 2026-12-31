# Media providers

<!-- agent-hint
covers: the MediaProvider template class, the loader and the media_providers section
source: ovos_plugin_manager/media_provider.py, ovos_plugin_manager/templates/media_provider.py
generated: no
verify: python3 docs/check_examples.py
see: media-backend.md, skills-and-streams.md
-->

A media provider plugin searches a catalog, for example a radio directory or a music service, and returns items that can play. A provider plugin takes the place of an OCP search skill. The group is `opm.media.provider`.

## Install the extra

The provider types use [mediavocab](https://pypi.org/project/mediavocab/). Install it with the `media` extra.

```bash
uv pip install --prerelease=allow "ovos-plugin-manager[media]"
```

## Write a provider

```python
from ovos_plugin_manager.templates.media_provider import MediaProvider


class MyRadio(MediaProvider):
    name = "my-radio"

    def search(self, signals, lang="en-us", *, supported_playback_types=None,
               blocked_genres=None, region=None, session_id=None):
        return []  # a list of mediavocab Release objects
```

```toml
[project.entry-points."opm.media.provider"]
my-radio = "my_package:MyRadio"
```

<!-- check: methods templates/media_provider.py:MediaProvider -->

| Method | Use |
| :--- | :--- |
| `search(signals, lang='en-us', *, supported_playback_types=None, blocked_genres=None, region=None, session_id=None)` | the plugin implements it. Return a list of `Release` |
| `catalog_names()` | optional. Yield `(label, name)` for each name in a fixed catalogue, such as `("radio_station", "Cadena SER")` |
| `shutdown()` | release resources |

`signals` is a `mediavocab.Signals` object that describes the request. The other arguments narrow the search. The constructor is `MediaProvider(config=None)`.

The names from `catalog_names` show the OCP pipeline that a request is for media: "pon cadena ser" asks for a station, and "pon la mesa" asks to set the table. Yield full names, one at a time. The pipeline reads them one time, on a thread of its own, and keeps them on disk. A provider that only knows its catalogue through a search does not implement the method.

## Load providers

```python
from ovos_plugin_manager.media_provider import load_media_providers

providers = load_media_providers()  # name to instance
```

`load_media_providers` builds each installed provider. It skips a provider whose settings have `"enabled": false`. It logs a provider that fails to load and continues. A provider that lacks a key or network access must return an empty list from `search`.

```json
{
  "media_providers": {
    "my-radio": {"enabled": true}
  }
}
```

The settings of a provider are under `media_providers` > `<entry point name>`.

## Helpers

<!-- check: functions media_provider.py -->

| Function | Result |
| :--- | :--- |
| `find_media_provider_plugins()` | name to class of each installed provider |
| `load_media_provider_plugin(module_name)` | one class, or `None` |
| `get_media_provider_configs()` | plugin name to its published settings |
| `get_media_provider_module_configs(module_name)` | the published settings of one provider |
| `load_media_providers(config=None)` | the instances, from `config` or the `media_providers` section |

---
[← Agent tools](agent-tools.md) · [Home](../index.md) · [Next →](media-backend.md)
