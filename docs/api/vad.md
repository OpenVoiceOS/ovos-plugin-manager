# Voice activity detection

<!-- agent-hint
covers: the VAD factory, the helpers and the VADEngine template class
source: ovos_plugin_manager/vad.py, ovos_plugin_manager/templates/vad.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, microphone.md
-->

A voice activity detection (VAD) plugin says whether a chunk of audio is silence. The listener uses it to find where speech starts and ends. The group is `opm.VAD`, with capital letters, and the settings group is `opm.VAD.config`.

## Build an engine

```python
from ovos_plugin_manager.vad import OVOSVADFactory

vad = OVOSVADFactory.create()  # reads `listener` > `VAD`
speech = vad.extract_speech(audio_bytes)
```

```json
{
  "listener": {
    "VAD": {
      "module": "my-vad",
      "my-vad": {"thresh": 0.5}
    }
  }
}
```

The factory needs a `module`. The module `dummy` selects the base class. A plugin that fails to load can name a `fallback_module`, as [configuration](../configuration.md#fallback-module) describes.

## VADEngine

The plugin extends `ovos_plugin_manager.templates.vad.VADEngine` and implements `is_silence`. The factory calls it with its settings block.

<!-- check: methods templates/vad.py:VADEngine -->

| Member | Use |
| :--- | :--- |
| `is_silence(chunk)` | return `True` when the chunk holds no speech. The plugin implements it |
| `extract_speech(audio)` | return the speech part of 16-bit audio |
| `reset()` | clear the state between utterances |
| `runtime_requirements` | offline |

`extract_speech` starts to collect when more than `thresh` of the recent frames hold speech. It returns when more than `thresh` of them are silent. It returns `None` when the audio ends before that.

<!-- check: settings templates/vad.py -->

| Settings key | Default |
| :--- | :--- |
| `padding_duration_ms` | `300` |
| `frame_duration_ms` | `30` |
| `thresh` | `0.8` |

The sample rate is the `sample_rate` argument, or `listener.sample_rate`, or 16000.

## Helpers

<!-- check: functions vad.py -->

| Function | Result |
| :--- | :--- |
| `find_vad_plugins()` | name to class of each installed plugin |
| `load_vad_plugin(module_name)` | one class, or `None` |
| `get_vad_configs()` | plugin name to its settings |
| `get_vad_module_configs(module_name)` | the settings of one plugin |
| `get_vad_config(config=None)` | the merged settings of the plugin that `module` names. Without a `module`, the `VAD` section |

---
[← Wake words](wake-word.md) · [Home](../index.md) · [Next →](microphone.md)
