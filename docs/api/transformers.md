# Transformers

<!-- agent-hint
covers: the transformer template classes, the runner services, their configuration sections, order and cancellation
source: ovos_plugin_manager/transformer_services.py, ovos_plugin_manager/templates/transformers.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, pipeline.md
-->

A transformer plugin changes one thing at a fixed point of the voice pipeline, for example the audio before speech to text or the sentence before speech. A runner service loads the transformers of one type and calls them in order. This page is for the author of a transformer and for a program that runs one.

## Write a transformer

```python
from ovos_plugin_manager.templates.transformers import UtteranceTransformer


class Lowercase(UtteranceTransformer):

    def __init__(self, config=None):
        super().__init__("my-lowercase", priority=40, config=config)

    def transform(self, utterances, context=None):
        return [u.lower() for u in utterances], {}
```

```toml
[project.entry-points."opm.transformer.text"]
my-lowercase = "my_package:Lowercase"
```

The entry point name is the key of the configuration section. A transformer that gets no settings reads the block of its `name` in that section.

## Enable it

A runner loads only the plugins that the configuration names. An entry with `"active": false` stays off.

```json
{
  "utterance_transformers": {
    "my-lowercase": {}
  }
}
```

## Run a chain

```python
from ovos_plugin_manager.transformer_services import UtteranceTransformersService

service = UtteranceTransformersService(config={"my-lowercase": {}})
utterances, context = service.transform(["Hello World"], {"lang": "en-US"})
service.shutdown()
```

The `config` argument is the whole configuration or the section itself. A mapping without the section key counts as the section. Each runner also takes a `bus`, or gets one later with `set_bus`. It has the `plugins` property, in order of execution, and `get_available_plugins`.

## The runners

<!-- check: source transformer_services.py templates/transformers.py utils/__init__.py -->

| Runner | Template class | Section | Group |
| :--- | :--- | :--- | :--- |
| `AudioTransformersService` | `AudioTransformer` | `audio_transformers` | `opm.transformer.audio` |
| `UtteranceTransformersService` | `UtteranceTransformer` | `utterance_transformers` | `opm.transformer.text` |
| `MetadataTransformersService` | `MetadataTransformer` | `metadata_transformers` | `opm.transformer.metadata` |
| `IntentTransformersService` | `IntentTransformer` | `intent_transformers` | `opm.transformer.intent` |
| `DialogTransformersService` | `DialogTransformer` | `dialog_transformers` | `opm.transformer.dialog` |
| `TTSTransformersService` | `TTSTransformer` | `tts_transformers` | `opm.transformer.tts` |

The package has no runner for `TypedSlotsTransformer`, the `opm.transformer.typed_slots` group.

## What each method receives

<!-- check: methods templates/transformers.py:UtteranceTransformer -->

| Utterance transformer | Returns |
| :--- | :--- |
| `transform(utterances, context=None)` | `(utterances, context changes)` |

<!-- check: methods templates/transformers.py:MetadataTransformer -->

| Metadata transformer | Returns |
| :--- | :--- |
| `transform(context=None)` | a context dictionary |

<!-- check: methods templates/transformers.py:IntentTransformer -->

| Intent transformer | Returns |
| :--- | :--- |
| `transform(intent)` | the `IntentHandlerMatch`, with the same `match_type` and `skill_id` |

<!-- check: methods templates/transformers.py:DialogTransformer -->

| Dialog transformer | Returns |
| :--- | :--- |
| `transform(dialog, context=None)` | `(dialog, context)` |

<!-- check: methods templates/transformers.py:TTSTransformer -->

| TTS transformer | Returns |
| :--- | :--- |
| `transform(wav_file, context=None)` | `(wav_file, context)` |

<!-- check: methods templates/transformers.py:TypedSlotsTransformer -->

| Typed slots transformer | Returns |
| :--- | :--- |
| `transform(utterances, declared_types, session)` | a dictionary of slots. `supported_types` names the types |

An audio transformer receives the audio in chunks. The runner calls `feed_audio_chunk`, `feed_hotword_chunk` and `feed_speech_chunk`, and the plugin overrides these hooks.

<!-- check: methods templates/transformers.py:AudioTransformer -->

| Audio transformer hook | Audio |
| :--- | :--- |
| `on_audio(audio_data)` | audio that is not speech |
| `on_hotword(audio_data)` | the wake word |
| `on_speech(audio_data)` | speech |
| `on_speech_end(audio_data)` | the whole spoken part |
| `transform(audio_data)` | return `(audio, context)` |

`AudioLanguageDetector` is an audio transformer that implements `detect(audio_data, valid_langs=None)`, which returns `(lang, probability)`. Its `transform` puts `stt_lang` and `lang_probability` in the context.

The utterance, metadata and intent runners drop the output of a transformer that returns the wrong shape. Each runner logs a transformer that raises an error and continues the chain. The dialog, TTS and audio runners do not check the types of the output. The audio runner can keep the audio of a transformer that fails after `on_speech_end`. For dialogs, see [issue 526](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/526).

## Order

A runner calls the plugin with the lowest `priority` first. The default priority is 50. An `order` list in the section replaces the priorities. A plugin that is not in the list does not run.

```json
{
  "utterance_transformers": {
    "order": ["first-plugin", "second-plugin"]
  }
}
```

The argument `sort_ascending=False` turns the order around. It is deprecated.

## Cancel an utterance

A transformer stops the chain when its context has `"canceled": true`. It gives the reason in `cancel_reason`. Without a reason, the runner writes `other`. The runner writes `cancel_by` with the name of the plugin. The program that runs the chain ends the utterance. The intent runner has no cancellation.

## Skills that dialog transformers leave alone

`DialogTransformersService` does not change the dialog of a skill in `blacklisted_skills`. The default list holds `skill-ovos-icanhazdadjokes.openvoiceos`.

## The audio section

`AudioTransformersService` also reads `listener` > `audio_transformers`, which is deprecated. The top level `audio_transformers` section wins.

---
[← Text analysis](text-analysis.md) · [Home](../index.md) · [Next →](pipeline.md)
