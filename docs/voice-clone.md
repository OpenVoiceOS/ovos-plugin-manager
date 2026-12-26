# Voice cloning

<!-- agent-hint
covers: the VoiceClonePlugin template class, the factory and the voice_clone section
source: ovos_plugin_manager/vc.py, ovos_plugin_manager/templates/vc.py
generated: no
verify: python3 docs/check_examples.py
see: api/tts.md, writing-plugins.md
-->

A voice cloning plugin takes recorded speech and a short sample of another speaker. It returns the same words in the voice of the sample. It takes audio only. Speech from text in a cloned voice is the work of a [TTS plugin](api/tts.md). The group is `opm.vc`.

## Use a plugin

```python
from ovos_plugin_manager.vc import load_voice_clone_plugin

plugin_class = load_voice_clone_plugin("my-voice-clone")
cloner = plugin_class({"model_path": "/path/to/model.onnx"})
output = cloner.clone_voice("source.wav", "reference.wav")
```

The configuration section is `voice_clone`.

```json
{
  "voice_clone": {
    "module": "my-voice-clone",
    "my-voice-clone": {"model_path": "/path/to/model.onnx"}
  }
}
```

`OVOSVoiceClonerFactory.create(config)` builds the class that the section names, and raises `RuntimeError` when it is not installed. The plugin receives an empty settings dictionary from `create`. To give a plugin its settings, call the class as in the first example.

## VoiceClonePlugin

The plugin extends `ovos_plugin_manager.templates.vc.VoiceClonePlugin` and publishes its class.

```toml
[project.entry-points."opm.vc"]
my-voice-clone = "my_package:MyVoiceClone"
```

<!-- check: methods templates/vc.py:VoiceClonePlugin -->

| Member | Use |
| :--- | :--- |
| `clone_voice(audio, reference_voice, out_path=None)` | abstract. Return the path of the output WAV file |
| `sample_rate` | the sample rate of the output, 24000 unless the plugin changes it |
| `available_languages` | the languages of the plugin. An empty list means any language |

The constructor is `VoiceClonePlugin(config=None)`. `audio` and `reference_voice` are paths of WAV files.

## Helpers

<!-- check: functions vc.py -->

| Function | Result |
| :--- | :--- |
| `find_voice_clone_plugins()` | name to class of each installed plugin |
| `load_voice_clone_plugin(module_name)` | one class, or `None` |
| `get_voice_clone_config(config=None, module=None)` | the merged settings of one module |

---
[← Language](api/language.md) · [Home](index.md) · [Next →](api/text-analysis.md)
