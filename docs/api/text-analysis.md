# Phonemes, text analysis and embeddings

<!-- agent-hint
covers: the G2P, audio to phoneme, keyword, segmentation, tokenization, part of speech, triples and embeddings plugin types
source: ovos_plugin_manager/g2p.py, ovos_plugin_manager/keywords.py, ovos_plugin_manager/templates/embeddings.py, ovos_plugin_manager/triples.py
generated: no
verify: python3 docs/check_examples.py
see: ../plugin-types.md, ../configuration.md
-->

These plugin types turn text or audio into data: phonemes, keywords, sentences, tokens, tags, triples or vectors. This page lists the method that each plugin implements and the factory that builds it.

## Phonemes

`OVOSG2PFactory.create(config=None)` builds a grapheme to phoneme plugin from the `g2p` section. Without a module, or with `dummy`, it builds the base class.

```python
from ovos_plugin_manager.g2p import OVOSG2PFactory

g2p = OVOSG2PFactory.create({"g2p": {"module": "my-g2p"}})
phonemes = g2p.utterance2ipa("hello world", "en-US")
```

A G2P plugin extends `Grapheme2PhonemePlugin` and implements `get_ipa`, `get_arpa` or both. Each of the two methods converts the result of the other when the plugin does not write it.

<!-- check: methods templates/g2p.py:Grapheme2PhonemePlugin -->

| Method | Use |
| :--- | :--- |
| `get_ipa(word, lang, ignore_oov=False)` | the IPA phonemes of one word |
| `get_arpa(word, lang, ignore_oov=False)` | the ARPA phonemes of one word |
| `utterance2ipa(utterance, lang, ignore_oov=False)` | the IPA phonemes of a sentence |
| `utterance2arpa(utterance, lang, ignore_oov=False)` | the ARPA phonemes of a sentence |
| `utterance2visemes(utterance, lang, default_dur=0.1)` | `(viseme, end time)` items. The end time is in seconds from the start of the speech |
| `available_languages` | the languages of the plugin |

A plugin raises `OutOfVocabulary` for a word without phonemes.

`OVOSAudio2IPAFactory.create(config=None)` builds an audio to phoneme plugin from the `audio2ipa` section. It has no default. The plugin extends `Audio2IPA` and implements `get_ipa(audio_data)`.

## Keywords, segments, tokens and tags

| Factory | Section | The plugin implements |
| :--- | :--- | :--- |
| `keywords.OVOSKeywordExtractorFactory` | `keyword_extract` | `KeywordExtractor.extract(text, lang=None)`, keyword to score |
| `segmentation.OVOSUtteranceSegmenterFactory` | `segmentation` | `Segmenter.segment(text, lang=None)`, a list of sentences |
| `tokenization.OVOSTokenizerFactory` | `tokenization` | `Tokenizer.span_tokenize(text, lang=None)`, `(start, end, token)` items |
| `postag.OVOSPosTaggerFactory` | `postag` | `PosTagger.postag(spans, lang=None)`, `(start, end, word, tag)` items |

Give `create` the section itself, with the module name and its block.

```python
from ovos_plugin_manager.segmentation import OVOSUtteranceSegmenterFactory

config = {"module": "my-segmenter", "my-segmenter": {"some_key": 1}}
segmenter = OVOSUtteranceSegmenterFactory.create(config)
```

When the plugin fails to load, these four factories return an object of the base class.

## Triples

A triples plugin extends `TriplesExtractor` and implements `extract_triples(documents)`, which returns `(subject, predicate, object)` items. The `first_person_token` settings key names the speaker in those items. Its default is `USER`.

## Embeddings

<!-- check: implements templates/embeddings.py -->

| Class | The plugin implements |
| :--- | :--- |
| `TextEmbedder` | `get_embeddings`, from a text |
| `VoiceEmbedder` | `get_embeddings`, from audio |
| `ImageEmbedder` | `get_embeddings`, from an image frame |
| `FaceEmbedder` | `get_embeddings`, from a face frame |
| `EmbeddingsDB` | each operation below, except `distance`. The base class computes `distance` |

<!-- check: methods templates/embeddings.py:EmbeddingsDB -->

| EmbeddingsDB method |
| :--- |
| `create_collection(name, metadata=None)` |
| `get_collection(name)` |
| `delete_collection(name)` |
| `list_collections()` |
| `add_embeddings(key, embedding, metadata=None, collection_name=None)` |
| `get_embeddings(key, collection_name=None, return_metadata=False)` |
| `delete_embeddings(key, collection_name=None)` |
| `query(embeddings, top_k=5, return_metadata=False, collection_name=None)` |
| `count_embeddings_in_collection(collection_name=None)` |
| `distance(embeddings_a, embeddings_b, metric='cosine', alpha=0.5, beta=0.5, p=3, euclidean_weights=None, covariance_matrix=None)` |

`ovos_plugin_manager.embeddings` has a `find_*` and a `load_*` function for each of the five classes. It has no factory.

## Limits

- `find_triples_plugins` and `load_triples_plugin` read the `opm.coreference` group, not `opm.triples`. Load a triples plugin with `find_plugins(PluginTypes.TRIPLES)`.
- The keyword, segmentation, tokenization and part of speech factories give the plugin an empty settings dictionary when `create` gets no argument. Pass the section, as in the example.

---
[← Voice cloning](../voice-clone.md) · [Home](../index.md) · [Next →](transformers.md)
