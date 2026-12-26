# Writing a plugin

<!-- agent-hint
covers: how to make a plugin class, publish it and publish its settings
source: ovos_plugin_manager/templates/stt.py:STT, ovos_plugin_manager/utils/__init__.py:find_plugins, ovos_plugin_manager/utils/config.py:load_plugin_configs
generated: no
verify: python3 docs/check_examples.py
see: plugin-types.md, configuration.md
-->

This page shows the three steps to a plugin: a class, an entry point and, when the plugin has variants, a settings entry point. The example is a speech to text plugin. Each other type works the same way with its own group and [template class](plugin-types.md).

## The class

Extend the template class of the type. An `STT` plugin implements `available_languages` and `execute`.

```python
# my_stt_plugin/__init__.py
from ovos_utils import classproperty

from ovos_plugin_manager.templates.stt import STT
from ovos_plugin_manager.utils.audio import AudioData


class MySTT(STT):

    @classproperty
    def available_languages(cls):
        return {"en-US", "de-DE"}

    def execute(self, audio: AudioData, language=None):
        language = language or self.lang
        return send_to_engine(audio, language)  # your engine call
```

The STT factory builds the class with the merged settings of the plugin as `self.config`.

## The entry point

Publish the class in `pyproject.toml`.

```toml
[project]
name = "my-stt-plugin"
dependencies = ["ovos-plugin-manager"]

[project.entry-points."opm.stt"]
my-stt = "my_stt_plugin:MySTT"
```

Install the package in the environment of the assistant.

```bash
uv pip install -e .
```

The entry point name is the `module` value in the configuration.

```json
{
  "stt": {"module": "my-stt"}
}
```

## Settings for each variant

A plugin that has several languages or voices can publish them. Add a second entry point with the name `<plugin name>.config` in the group `<plugin group>.config`.

```toml
[project.entry-points."opm.stt.config"]
"my-stt.config" = "my_stt_plugin:MY_STT_CONFIG"
```

The object is a dictionary of language to a list of settings.

```python
MY_STT_CONFIG = {
    "en-US": [
        {"lang": "en-US", "display_name": "My STT English", "offline": True, "priority": 50}
    ],
}
```

`priority` sets the order of the entries, and `display_name` and `offline` describe an entry to a configuration interface. A TTS entry can also give `gender`.

## Runtime requirements

Some template classes, for example `STT`, `TTS`, `HotWordEngine` and `PHALPlugin`, have a `runtime_requirements` class property. It describes the connectivity that the plugin needs. The plugin manager does not act on it. The `STT` and `TTS` classes use the defaults of `RuntimeRequirements`, which ask for network and internet access. A plugin that runs offline overrides the property.

```python
from ovos_utils import classproperty
from ovos_utils.process_utils import RuntimeRequirements

from ovos_plugin_manager.templates.stt import STT


class MyOfflineSTT(STT):

    @classproperty
    def runtime_requirements(cls):
        return RuntimeRequirements(internet_before_load=False,
                                   network_before_load=False,
                                   requires_internet=False,
                                   requires_network=False,
                                   no_internet_fallback=True,
                                   no_network_fallback=True)
```

The wake word, VAD, G2P and language classes declare an offline plugin.

---
[← Configuration](configuration.md) · [Home](index.md) · [Next →](api/stt.md)
