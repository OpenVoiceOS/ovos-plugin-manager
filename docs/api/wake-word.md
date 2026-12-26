# Wake words

<!-- agent-hint
covers: the wake word factory, the helpers, the HotWordEngine and HotWordVerifier template classes and the hotwords section
source: ovos_plugin_manager/wakewords.py, ovos_plugin_manager/templates/hotwords.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, vad.md
-->

A wake word plugin listens to the audio stream and says when the user said a phrase. The group is `opm.wake_word`, the settings group is `opm.wake_word.config` and the group of verifiers is `opm.wake_word.verifier`.

## Build a wake word

```python
from ovos_plugin_manager.wakewords import OVOSWakeWordFactory

config = {
    "hotwords": {
        "hey mycroft": {
            "module": "my-wake-word",
            "fallback_ww": "hey mycroft spare"
        },
        "hey mycroft spare": {"module": "my-other-wake-word"}
    }
}
engine = OVOSWakeWordFactory.create_hotword("hey mycroft", config)
```

The `hotwords` section has one entry for each phrase, not for each plugin. Each entry needs a `module`. When the phrase is not in the section, the factory tries it with `_` in place of each space, and then raises `ValueError`. When a plugin fails, the factory loads the entry that `fallback_ww` names.

## HotWordEngine

The plugin extends `ovos_plugin_manager.templates.hotwords.HotWordEngine`. The factory calls the class with the phrase and its entry. Without an entry, the constructor reads it from the `hotwords` section of the configuration.

<!-- check: methods templates/hotwords.py:HotWordEngine -->

| Member | Use |
| :--- | :--- |
| `update(chunk)` | give a chunk of raw audio to the engine |
| `found_wake_word()` | return `True` after a detection |
| `reset()` | clear the state for the next detection |
| `stop()` | stop the engine |
| `shutdown()` | release the engine |
| `runtime_requirements` | offline |

The plugin implements `update` and `found_wake_word`.

## Verifiers

A verifier checks the audio of a detection and rejects a false one. It extends `HotWordVerifier(config=None)` and implements `verify(chunk)`, which returns `True` for a real detection. `find_wake_word_verifier_plugins` and `load_wake_word_verifier_plugin` load verifiers. This package does not call them. The listener does.

## Helpers

<!-- check: functions wakewords.py -->

| Function | Result |
| :--- | :--- |
| `find_wake_word_plugins()` | name to class of each installed plugin |
| `load_wake_word_plugin(module_name)` | one class, or `None` |
| `find_wake_word_verifier_plugins()` | name to class of each verifier |
| `load_wake_word_verifier_plugin(module_name)` | one verifier class, or `None` |
| `get_ww_configs()` | plugin name to its settings |
| `get_ww_module_configs(module_name)` | the settings of one plugin |
| `get_ww_lang_configs(lang, include_dialects=False)` | plugin name to the settings for `lang` |
| `get_ww_supported_langs()` | language to plugin names |
| `get_hotwords_config(config=None)` | the `hotwords` section |
| `get_ww_id(plugin_name, ww_name, ww_config)` | `<plugin>_<phrase>_<hash of the settings>` |
| `get_wws(scan=False)` | read the files under the XDG data folder `OPM/ww_configs/<lang>/` |

`scan_wws()` is not written and raises `NotImplementedError`. `get_wws(scan=True)` logs a warning, skips the scan and reads the files that exist.

---
[← Text to speech](tts.md) · [Home](../index.md) · [Next →](vad.md)
