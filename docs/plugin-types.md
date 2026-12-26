# Plugin types

<!-- agent-hint
covers: every entry point group that ovos-plugin-manager loads, its discovery function and template class
source: ovos_plugin_manager/utils/__init__.py:PluginTypes, ovos_plugin_manager/utils/__init__.py:find_plugins
generated: no
verify: python3 docs/check_examples.py
see: writing-plugins.md, configuration.md
-->

This page lists the entry point group of each plugin type, the function that finds the installed plugins and the class that a plugin extends. A plugin is a Python object that a package publishes under one of these groups.

## Find and load a plugin

Each type has a module with a `find_*` function. It returns a dictionary of entry point name to loaded object.

```python
from ovos_plugin_manager.stt import find_stt_plugins, load_stt_plugin

for name, plugin_class in find_stt_plugins().items():
    print(name, plugin_class)
```

`load_stt_plugin(name)` returns one class. It returns `None` and logs a warning when the name is not installed.

The generic functions take a `PluginTypes` member.

```python
from ovos_plugin_manager.utils import PluginTypes, find_plugins, load_plugin

tts_plugins = find_plugins(PluginTypes.TTS)
engine_class = load_plugin("my-tts", PluginTypes.TTS)
```

A plugin that fails to import does not stop the discovery. The manager logs the error and leaves the plugin out.

## Audio and speech

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.stt` | `stt.find_stt_plugins` | `templates.stt.STT` |
| `opm.tts` | `tts.find_tts_plugins` | `templates.tts.TTS` |
| `opm.wake_word` | `wakewords.find_wake_word_plugins` | `templates.hotwords.HotWordEngine` |
| `opm.wake_word.verifier` | `wakewords.find_wake_word_verifier_plugins` | `templates.hotwords.HotWordVerifier` |
| `opm.VAD` | `vad.find_vad_plugins` | `templates.vad.VADEngine` |
| `opm.microphone` | `microphone.find_microphone_plugins` | `templates.microphone.Microphone` |
| `opm.g2p` | `g2p.find_g2p_plugins` | `templates.g2p.Grapheme2PhonemePlugin` |
| `opm.audio2ipa` | `audio2ipa.find_audio2ipa_plugins` | `templates.audio2ipa.Audio2IPA` |
| `opm.vc` | `vc.find_voice_clone_plugins` | `templates.vc.VoiceClonePlugin` |

## Text, language and intents

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.lang.translate` | `language.find_tx_plugins` | `templates.language.LanguageTranslator` |
| `opm.lang.detect` | `language.find_lang_detect_plugins` | `templates.language.LanguageDetector` |
| `opm.pipeline` | `pipeline.find_pipeline_plugins` | `templates.pipeline.PipelinePlugin` |
| `opm.keywords` | `keywords.find_keyword_extract_plugins` | `templates.keywords.KeywordExtractor` |
| `opm.segmentation` | `segmentation.find_segmentation_plugins` | `templates.segmentation.Segmenter` |
| `opm.tokenization` | `tokenization.find_tokenization_plugins` | `templates.tokenization.Tokenizer` |
| `opm.postag` | `postag.find_postag_plugins` | `templates.postag.PosTagger` |
| `opm.triples` | `triples.find_triples_plugins` | `templates.triples.TriplesExtractor` |
| `opm.embeddings` | `embeddings.find_embeddings_db_plugins` | `templates.embeddings.EmbeddingsDB` |
| `opm.embeddings.text` | `embeddings.find_text_embeddings_plugins` | `templates.embeddings.TextEmbedder` |
| `opm.embeddings.voice` | `embeddings.find_voice_embeddings_plugins` | `templates.embeddings.VoiceEmbedder` |
| `opm.embeddings.image` | `embeddings.find_image_embeddings_plugins` | `templates.embeddings.ImageEmbedder` |
| `opm.embeddings.face` | `embeddings.find_face_embeddings_plugins` | `templates.embeddings.FaceEmbedder` |

The `find_triples_plugins` function does not read the `opm.triples` group. See [limits](api/text-analysis.md#limits).

## Transformers

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.transformer.audio` | `audio_transformers.find_audio_transformer_plugins` | `templates.transformers.AudioTransformer` |
| `opm.transformer.text` | `text_transformers.find_utterance_transformer_plugins` | `templates.transformers.UtteranceTransformer` |
| `opm.transformer.metadata` | `metadata_transformers.find_metadata_transformer_plugins` | `templates.transformers.MetadataTransformer` |
| `opm.transformer.intent` | `intent_transformers.find_intent_transformer_plugins` | `templates.transformers.IntentTransformer` |
| `opm.transformer.typed_slots` | `typed_slots_transformers.find_typed_slots_transformer_plugins` | `templates.transformers.TypedSlotsTransformer` |
| `opm.transformer.dialog` | `dialog_transformers.find_dialog_transformer_plugins` | `templates.transformers.DialogTransformer` |
| `opm.transformer.tts` | `tts_transformers.find_tts_transformer_plugins` | `templates.transformers.TTSTransformer` |

## Agents and personas

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.agents.chat` | `agents.find_chat_plugins` | `templates.agents.ChatEngine` |
| `opm.agents.chat.multimodal` | `agents.find_multimodal_chat_plugins` | `templates.agents.MultimodalChatEngine` |
| `opm.agents.memory` | `agents.find_memory_plugins` | `templates.agents.AgentContextManager` |
| `opm.agents.multimodal_adapter` | `agents.find_multimodal_adapter_plugins` | `templates.agents.MultimodalAdapter` |
| `opm.agents.retrieval` | `agents.find_retrieval_plugins` | `templates.agents.RetrievalEngine` |
| `opm.agents.retrieval.documents` | `agents.find_document_indexer_plugins` | `templates.agents.DocumentIndexerEngine` |
| `opm.agents.retrieval.qa` | `agents.find_qa_indexer_plugins` | `templates.agents.QAIndexerEngine` |
| `opm.agents.reranker` | `agents.find_reranker_plugins` | `templates.agents.ReRankerEngine` |
| `opm.agents.summarizer` | `agents.find_summarizer_plugins` | `templates.agents.SummarizerEngine` |
| `opm.agents.summarizer.chat` | `agents.find_chat_summarizer_plugins` | `templates.agents.ChatSummarizerEngine` |
| `opm.agents.extractive_qa` | `agents.find_extractive_qa_plugins` | `templates.agents.ExtractiveQAEngine` |
| `opm.agents.nli` | `agents.find_natural_language_inference_plugins` | `templates.agents.NaturalLanguageInferenceEngine` |
| `opm.agents.coref` | `agents.find_coreference_plugins` | `templates.agents.CoreferenceEngine` |
| `opm.agents.yesno` | `agents.find_yesno_plugins` | `templates.agents.YesNoEngine` |
| `opm.agents.option_matcher` | `agents.find_option_matcher_plugins` | `templates.agents.OptionMatcherEngine` |
| `opm.agents.toolbox` | `persona.find_toolbox_plugins` | `templates.agent_tools.ToolBox` |
| `opm.plugin.persona` | `persona.find_persona_plugins` | a dictionary, not a class |

## Media, screen, hardware and skills

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.media.audio` | `ocp.find_ocp_audio_plugins` | `templates.media.AudioPlayerBackend` |
| `opm.media.video` | `ocp.find_ocp_video_plugins` | `templates.media.VideoPlayerBackend` |
| `opm.media.web` | `ocp.find_ocp_web_plugins` | `templates.media.WebPlayerBackend` |
| `opm.media.provider` | `media_provider.find_media_provider_plugins` | `templates.media_provider.MediaProvider` |
| `opm.ocp.extractor` | `ocp.find_ocp_plugins` | `templates.ocp.OCPStreamExtractor` |
| `opm.gui` | `gui.find_gui_plugins` | `templates.gui.GUIExtension` |
| `opm.gui_adapter` | `gui.find_gui_adapter_plugins` | `templates.gui.AbstractGUIPlugin` |
| `opm.control_panel.page` | `control_panel.find_control_panel_page_plugins` | `templates.control_panel.ControlPanelPage` |
| `opm.phal` | `phal.find_phal_plugins` | `templates.phal.PHALPlugin` |
| `opm.phal.admin` | `phal.find_admin_plugins` | `templates.phal.AdminPlugin` |
| `opm.skill` | `skills.find_skill_plugins` | a skill class from ovos-workshop |

The groups of the deprecated types are on the [deprecated page](deprecated.md).

---
[Home](index.md) · [Next →](configuration.md)
