# Speech to text

<!-- agent-hint
covers: the STT factory, the helper functions and the STT and StreamingSTT template classes
source: ovos_plugin_manager/stt.py, ovos_plugin_manager/templates/stt.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, ../writing-plugins.md
-->

A speech to text (STT) plugin turns audio into a transcription. This page is for the program that loads an STT plugin and for the author of one. The group is `opm.stt`, and the settings group is `opm.stt.config`.

## Build an engine

```python
from ovos_plugin_manager.stt import OVOSSTTFactory

stt = OVOSSTTFactory.create()  # reads the `stt` section
```

```json
{
  "stt": {
    "module": "my-stt",
    "lang": "en-US",
    "my-stt": {"model": "base"}
  }
}
```

`create` logs a failure and raises the error. `get_class` returns the class without building it.

## STT

The plugin extends `ovos_plugin_manager.templates.stt.STT`.

<!-- check: methods templates/stt.py:STT -->

| Member | Use |
| :--- | :--- |
| `execute(audio, language=None)` | abstract. Return the best transcription of the audio |
| `available_languages` | abstract class property. The BCP-47 tags that the engine supports |
| `transcribe(audio, lang=None)` | return `[(text, 1.0)]` from `execute` |
| `bind(detector)` | attach a language detector for `lang="auto"` |
| `detect_language(audio, valid_langs=None)` | run the bound detector. Without one, raise `NotImplementedError` |
| `lang` | the `lang` of the plugin settings, or the language of the session |
| `runtime_requirements` | the connectivity that the plugin needs |

With `lang="auto"`, `transcribe` uses the bound detector. When detection fails, it uses `self.lang`.

The `audio` argument is an [`AudioData`](../../ovos_plugin_manager/utils/audio.py) object.

## StreamingSTT

`StreamingSTT` takes audio while the user speaks. The plugin implements `create_streaming_thread`, which returns a `StreamThread`.

<!-- check: methods templates/stt.py:StreamingSTT -->

| Member | Use |
| :--- | :--- |
| `stream_start(language=None)` | stop the active stream and start one |
| `stream_data(data)` | queue a chunk of raw audio |
| `stream_stop()` | end the stream and return the final text, or `None` without a stream |
| `create_streaming_thread()` | abstract. Return the worker thread |
| `execute(audio=None, language=None)` | the same as `stream_stop`. The arguments have no effect |
| `transcribe(audio=None, lang=None)` | return `[(text, 1.0)]` of the active stream |

The `StreamThread` subclass implements `handle_audio_stream(audio, language)`. It reads chunks from the generator `audio` and stores the transcription in `self.text`.

## Helpers

<!-- check: functions stt.py -->

| Function | Result |
| :--- | :--- |
| `find_stt_plugins()` | name to class of each installed plugin |
| `load_stt_plugin(module_name)` | one class, or `None` |
| `get_stt_configs()` | plugin name to its settings |
| `get_stt_module_configs(module_name)` | the settings of one plugin, each list in ascending priority |
| `get_stt_lang_configs(lang, include_dialects=False)` | plugin name to the settings for `lang`, in ascending priority |
| `get_stt_supported_langs()` | language to plugin names |
| `get_stt_config(config=None, module=None)` | the merged settings that the factory uses |

`get_stt_config` raises `ValueError` when the result has no `lang`.

---
[← Writing a plugin](../writing-plugins.md) · [Home](../index.md) · [Next →](tts.md)
