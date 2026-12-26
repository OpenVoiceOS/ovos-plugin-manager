# Language detection and translation

<!-- agent-hint
covers: the two language factories, the LanguageDetector and LanguageTranslator template classes and the language section
source: ovos_plugin_manager/language.py, ovos_plugin_manager/templates/language.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, stt.md
-->

A detection plugin names the language of a text. A translation plugin turns a text into another language. The groups are `opm.lang.detect` and `opm.lang.translate`, and each has a `.config` settings group.

## Detect and translate

```python
from ovos_plugin_manager.language import OVOSLangDetectionFactory, OVOSLangTranslationFactory

detector = OVOSLangDetectionFactory.create()
translator = OVOSLangTranslationFactory.create()

lang = detector.detect("bom dia")
text = translator.translate("bom dia", target="en", source=lang)
```

```json
{
  "language": {
    "detection_module": "my-detector",
    "translation_module": "my-translator",
    "my-translator": {"fallback_module": "my-other-translator"}
  }
}
```

The detection factory reads `detection_module`, or `module`. The translation factory reads `translation_module`, or `module`. Without a name it raises `ValueError`. A plugin that fails can name a `fallback_module`.

## LanguageDetector

<!-- check: methods templates/language.py:LanguageDetector -->

| Member | Use |
| :--- | :--- |
| `detect(text)` | return the language tag of the text. The plugin implements it |
| `detect_probs(text)` | return tag to probability. The plugin implements it |
| `available_languages` | the tags that the plugin detects |
| `runtime_requirements` | offline |

The constructor is `LanguageDetector(config=None)`.

## LanguageTranslator

<!-- check: methods templates/language.py:LanguageTranslator -->

| Member | Use |
| :--- | :--- |
| `translate(text, target=None, source=None)` | return the translation. The plugin implements it |
| `translate_dict(data, lang_tgt, lang_src='en')` | translate each string value of a dictionary, in place |
| `translate_list(data, lang_tgt, lang_src='en')` | translate each string of a list, in place |
| `available_languages` | the tags that the plugin translates between |
| `supported_translations(source_lang)` | the targets for one source language. The plugin implements it |
| `runtime_requirements` | offline |

## Helpers

<!-- check: functions language.py -->

| Function | Result |
| :--- | :--- |
| `find_lang_detect_plugins()` | name to class of each detection plugin |
| `load_lang_detect_plugin(module_name)` | one detection class, or `None` |
| `find_tx_plugins()` | name to class of each translation plugin |
| `load_tx_plugin(module_name)` | one translation class, or `None` |

---
[← Microphone](microphone.md) · [Home](../index.md) · [Next →](../voice-clone.md)
