# Text to speech

<!-- agent-hint
covers: the TTS factory, the voice helpers and the TTS, StreamingTTS and ConcatTTS template classes
source: ovos_plugin_manager/tts.py, ovos_plugin_manager/templates/tts.py, ovos_plugin_manager/utils/tts_cache.py
generated: no
verify: python3 docs/check_examples.py
see: ../configuration.md, ../writing-plugins.md
-->

A text to speech (TTS) plugin turns a sentence into an audio file. This page is for the program that loads a TTS plugin and for the author of one. The group is `opm.tts`, and the settings group is `opm.tts.config`.

## Synthesize a sentence

```python
from ovos_plugin_manager.tts import OVOSTTSFactory

tts = OVOSTTSFactory.create()  # reads the `tts` section
audio_file, phonemes = tts.synth("Hello world")
```

```json
{
  "tts": {
    "module": "my-tts",
    "my-tts": {"voice": "alan", "sentence_tokenize": true}
  }
}
```

`create` builds the class, sets its `plugin_id` and runs its validator. It raises `ValueError` without a `module`. It raises `RuntimeError` for a name that is not installed and for a plugin that fails to import. The log holds the import error. It raises the error of the plugin when the constructor or a check fails.

## TTS

The plugin extends `ovos_plugin_manager.templates.tts.TTS`. Its constructor is `TTS(config=None, validator=None, audio_ext='wav', phonetic_spelling=True, ssml_tags=None)`.

<!-- check: methods templates/tts.py:TTS -->

| Member | Use |
| :--- | :--- |
| `get_tts(sentence, wav_file, lang=None, voice=None)` | write the audio to `wav_file` and return `(wav_file, phonemes)`. The plugin implements it |
| `available_languages` | class property. The plugin implements it |
| `synth(sentence, ctxt=None, **kwargs)` | return `(audio_file, phonemes)`, from the cache or from `get_tts` |
| `execute(sentence, ident=None, listen=False, **kwargs)` | synthesize and put the audio in the playback queue |
| `init(bus, playback)` | connect the playback queue. `execute` needs it. It raises `ValueError` without `playback` |
| `preprocess_sentence(sentence)` | split an utterance into the chunks to synthesize |
| `validate_ssml(utterance)` | remove the SSML tags that the engine does not support |
| `viseme(phonemes)` | turn `"phoneme:duration"` pairs into visemes, or `None` |
| `modify_tag(tag)` | rewrite a supported SSML tag |
| `stop()` | stop the playback |
| `shutdown()` | stop the engine |

The playback thread belongs to `ovos-audio`. A program without it calls `synth` or `get_tts`.

## Settings keys

The base class reads these keys of the plugin settings.

<!-- check: settings templates/tts.py utils/tts_cache.py -->

| Key | Default | Effect |
| :--- | :--- | :--- |
| `voice` | `"default"` | the voice name |
| `lang` | the language of the session | the language of the engine |
| `enable_cache` | `True` | use the file of an earlier request for the same sentence. With `False`, each request synthesizes again, and the files stay in the cache folder |
| `sentence_tokenize` | off | split an utterance into sentences |
| `log_timestamps` | `False` | log the time of each synthesis step |
| `persist_cache` | `False` | keep the cache after a restart |
| `persist_thresh` | `1` | the number of requests of one sentence at which it persists |
| `min_free_percent` | `75` | the cleanup removes old files when the free disk is below this percentage and below 50 MB |
| `preloaded_cache` | a directory in the XDG cache | a directory of ready files |

`synth` does not check the file that `get_tts` writes. See [issue 547](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/547). Two threads that ask for the same sentence can read a file that is not complete. See [issue 551](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/551).

## StreamingTTS

`StreamingTTS` sends the audio while the engine makes it. The plugin implements `stream_tts`, an asynchronous generator of `bytes`.

<!-- check: methods templates/tts.py:StreamingTTS -->

| Member | Use |
| :--- | :--- |
| `stream_tts(sentence, **kwargs)` | yield the audio chunks. The plugin implements it |
| `init(bus=None, playback=None, callbacks=None)` | connect the playback queue and the player |
| `generate_audio(sentence, wav_file, play_streaming=True, listen=False, message=None, plugin_kwargs=None)` | stream into a file and, if set, into a player |
| `get_tts(sentence, wav_file, **kwargs)` | run `generate_audio` and return `(wav_file, None)` |

The class streams to the player only when the settings have `enable_streaming`. Else it works as a normal `TTS`. A stream without audio raises no error. See [issue 549](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/549).

`StreamingTTSCallbacks` runs the player and emits the audio messages of the bus. The player command comes from the `play_args` argument, or from the `play_args` settings key. Give a list, or a string that `shlex.split` can parse. Without either, the class takes the first installed player of `ffplay`, `paplay` and `aplay`, and raises `RuntimeError` when none is installed.

## ConcatTTS

`ConcatTTS` joins recorded files with `sox`. The plugin implements `sentence_to_files`, which returns `(files, phonemes)`. The settings keys are `sounds`, `time_step`, `channels` and `rate`.

## Voices

<!-- check: functions tts.py -->

| Function | Result |
| :--- | :--- |
| `find_tts_plugins()` | name to class of each installed plugin |
| `load_tts_plugin(module_name)` | one class, or `None` |
| `get_tts_configs()` | plugin name to its settings |
| `get_tts_module_configs(module_name)` | the settings of one plugin, each list in ascending priority |
| `get_tts_lang_configs(lang, include_dialects=False)` | plugin name to the settings for `lang`, in the order of the plugin |
| `get_tts_supported_langs()` | language to plugin names |
| `get_tts_config(config=None, module=None)` | the merged settings that the factory uses |
| `get_voice_id(plugin_name, lang, tts_config)` | `<plugin>_<lang>_<hash of the settings>` |
| `scan_voices()` | write one JSON file for each voice under the XDG data folder `OPM/voice_configs/<lang>/` |
| `get_voices(scan=False)` | read those files. `scan=True` writes them first |

---
[← Speech to text](stt.md) · [Home](../index.md) · [Next →](wake-word.md)
