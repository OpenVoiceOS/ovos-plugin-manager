# Microphone

<!-- agent-hint
covers: the microphone factory, the helpers and the Microphone template class
source: ovos_plugin_manager/microphone.py, ovos_plugin_manager/templates/microphone.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, vad.md
-->

A microphone plugin gives the listener raw audio from a source, for example a sound card or a file. The group is `opm.microphone`.

## Build a microphone

```python
from ovos_plugin_manager.microphone import OVOSMicrophoneFactory

mic = OVOSMicrophoneFactory.create()  # reads `listener` > `microphone`
mic.start()
chunk = mic.read_chunk()
mic.stop()
```

```json
{
  "listener": {
    "microphone": {
      "module": "my-microphone",
      "my-microphone": {"sample_rate": 16000}
    }
  }
}
```

The factory needs a `module`. It gives the keys of the settings block to the class as keyword arguments, without `fallback_module`.

## Microphone

The plugin extends the data class `ovos_plugin_manager.templates.microphone.Microphone` and implements `start`, `read_chunk` and `stop`.

<!-- check: methods templates/microphone.py:Microphone -->

| Member | Use |
| :--- | :--- |
| `start()` | open the source |
| `read_chunk()` | return the next chunk of audio, or `None` |
| `stop()` | close the source |
| `frames_per_chunk` | the number of frames in one chunk |
| `seconds_per_chunk` | the duration of one chunk |

<!-- check: attributes templates/microphone.py:Microphone -->

| Field | Default |
| :--- | :--- |
| `sample_rate` | `16000` |
| `sample_width` | `2` bytes |
| `sample_channels` | `1` |
| `chunk_size` | `4096` bytes |

## Helpers

`ovos_plugin_manager.microphone` has `find_microphone_plugins` and `load_microphone_plugin`. `get_microphone_config` is deprecated. Read the `listener` section of the configuration.

---
[← Voice activity detection](vad.md) · [Home](../index.md) · [Next →](language.md)
