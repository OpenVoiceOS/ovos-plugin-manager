# Configuration

<!-- agent-hint
covers: the config section that each factory reads, fallback modules, the config entry points and priority
source: ovos_plugin_manager/utils/config.py, ovos_plugin_manager/tts.py, ovos_plugin_manager/vad.py, ovos_plugin_manager/language.py
generated: no
verify: python3 docs/check_examples.py
see: writing-plugins.md, api/stt.md
-->

A factory reads a section of the OVOS configuration, selects a plugin and builds it. This page lists the sections and the helpers that resolve them. The configuration is `mycroft.conf`, as `ovos-config` loads it.

## Factories

<!-- check: factories stt.py tts.py wakewords.py vad.py microphone.py g2p.py audio2ipa.py language.py vc.py keywords.py segmentation.py tokenization.py postag.py coreference.py gui.py -->

| Factory | Section | Module when none is set |
| :--- | :--- | :--- |
| `OVOSSTTFactory` | `stt` | none, the factory needs one |
| `OVOSTTSFactory` | `tts` | none, `create` raises `ValueError` |
| `OVOSWakeWordFactory` | `hotwords`, one entry for each word | none, each entry needs one |
| `OVOSVADFactory` | `listener`, `VAD` | none, `"dummy"` selects the base class |
| `OVOSMicrophoneFactory` | `listener`, `microphone` | none, the factory needs one |
| `OVOSG2PFactory` | `g2p` | `"dummy"`, the base class |
| `OVOSAudio2IPAFactory` | `audio2ipa` | none, the factory needs one |
| `OVOSLangDetectionFactory` | `language`, `detection_module` | none, the factory needs one |
| `OVOSLangTranslationFactory` | `language`, `translation_module` | none, the factory needs one |
| `OVOSVoiceClonerFactory` | `voice_clone` | none, the factory needs one |
| `OVOSKeywordExtractorFactory` | `keyword_extract` | `ovos-keyword-plugin-dummy` |
| `OVOSUtteranceSegmenterFactory` | `segmentation` | `ovos-segmentation-plugin-quebrafrases` |
| `OVOSTokenizerFactory` | `tokenization` | `ovos-tokenization-plugin-quebrafrases` |
| `OVOSPosTaggerFactory` | `postag` | `ovos-postag-plugin-dummy` |
| `OVOSCoreferenceSolverFactory` | `coref` | `"dummy"` |
| `OVOSGuiFactory` | `gui` | `"generic"`, the base class |

The package declares no entry points of its own. A default that names a plugin needs the package that publishes it.

The `module` key names the plugin. A key with the same name holds the settings of that plugin.

```json
{
  "tts": {
    "module": "my-tts",
    "my-tts": {"voice": "alan"}
  }
}
```

## Fallback module

The STT and TTS factories do not follow a fallback. The VAD, microphone, G2P, language detection and translation factories do. They read `fallback_module` from the settings block of a plugin that fails, and try that plugin. The chain stops when it names no untried plugin, and the factory raises the last error.

```json
{
  "g2p": {
    "module": "my-g2p",
    "my-g2p": {"fallback_module": "dummy"}
  }
}
```

The wake word factory has a different key, `fallback_ww`. See [wake words](api/wake-word.md).

## get_plugin_config

`ovos_plugin_manager.utils.config.get_plugin_config(config, section, module)` returns one dictionary for one plugin.

1. It takes the section from `config`, or from the loaded configuration when `config` is `None`. When the section is absent, it uses the whole mapping as the section.
2. It takes the settings block of `module`. The default `module` is the `module` key of the section.
3. It adds each section value that is not a dictionary, when the block does not set it. It does not copy `translation_module` and `detection_module`. When a module name is known, the result has `module`, the name of the plugin.
4. It adds the top level `lang`, except for the `hotwords`, `VAD`, `listener` and `gui` sections.

A block value wins over a section value.

```python
from ovos_plugin_manager.utils.config import get_plugin_config

config = {
    "lang": "en-US",
    "tts": {
        "module": "ovos_tts_plugin_espeakng",
        "ovos_tts_plugin_espeakng": {"lang": "de-DE", "voice": "german-mbrola-5"}
    }
}
tts_config = get_plugin_config(config, "tts")
```

Here `tts_config["lang"]` is `de-DE`, because the block of the plugin wins over the top level value.

## Settings that a plugin ships

A plugin can publish the settings that it supports, for example one entry for each voice. It adds an entry point with the name `<plugin name>.config` to the group `<plugin group>.config`, for example `opm.tts.config`. The object is a dictionary of language to a list of settings.

<!-- check: functions utils/config.py -->

| Function | Result |
| :--- | :--- |
| `load_plugin_configs(plug_name, plug_type=None, normalize_language_keys=False)` | the object of one plugin |
| `load_configs_for_plugin_type(plug_type)` | plugin name to its object, for each installed plugin |
| `get_plugin_supported_languages(plug_type)` | language to a list of plugin names |
| `get_plugin_language_configs(plug_type, lang, include_dialects=False)` | plugin name to the settings for `lang` |
| `get_valid_plugin_configs(configs, lang, include_dialects)` | the settings of one plugin that match `lang` |
| `sort_plugin_configs(configs)` | each list in ascending order of `priority` |

For a user interface, `PluginUIHelper` in `ovos_plugin_manager.utils.ui` turns STT and TTS settings into a list of options.

`sort_plugin_configs` uses 60 when an entry has no `priority`. It puts the lowest number first. It drops a plugin whose list is empty or invalid. With `include_dialects`, `get_valid_plugin_configs` adds 15 to the priority of an entry for another dialect.

---
[← Plugin types](plugin-types.md) · [Home](index.md) · [Next →](writing-plugins.md)
