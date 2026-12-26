# Deprecated parts

<!-- agent-hint
covers: the deprecated solver, coreference, audio service, installation and hardware modules and the old entry point groups
source: ovos_plugin_manager/utils/__init__.py:DEPRECATED_ENTRYPOINTS, ovos_plugin_manager/solvers.py, ovos_plugin_manager/installation.py
generated: no
verify: python3 docs/check_examples.py
see: plugin-types.md, api/agents.md
-->

This page lists the parts that new code does not use, and what replaces each one. The package still loads them.

## Solver plugins

The solver classes in `ovos_plugin_manager.templates.solvers` are deprecated. The next major version removes them. Write an [agent engine](api/agents.md) instead.

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.solver.question` | `solvers.find_question_solver_plugins` | `templates.solvers.QuestionSolver` |
| `opm.solver.chat` | `solvers.find_chat_solver_plugins` | `templates.solvers.ChatMessageSolver` |
| `opm.solver.summarization` | `solvers.find_tldr_solver_plugins` | `templates.solvers.TldrSolver` |
| `opm.solver.entailment` | `solvers.find_entailment_solver_plugins` | `templates.solvers.EntailmentSolver` |
| `opm.solver.multiple_choice` | `solvers.find_multiple_choice_solver_plugins` | `templates.solvers.MultipleChoiceSolver` |
| `opm.solver.reading_comprehension` | `solvers.find_reading_comprehension_solver_plugins` | `templates.solvers.EvidenceSolver` |

| Solver class | Agent engine |
| :--- | :--- |
| `QuestionSolver` | `ChatEngine` or `RetrievalEngine` |
| `ChatMessageSolver` | `ChatEngine` |
| `CorpusSolver`, `QACorpusSolver` | `DocumentIndexerEngine` or `QAIndexerEngine` |
| `TldrSolver` | `SummarizerEngine` |
| `EvidenceSolver` | `ExtractiveQAEngine` |
| `MultipleChoiceSolver` | `ReRankerEngine` |
| `EntailmentSolver` | `NaturalLanguageInferenceEngine` |

A solver translates its input and output when the constructor has `enable_tx=True`. An agent engine does not translate.

The solver classes have open defects, for example [530](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/530), [536](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/536), [537](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/537) and [544](https://github.com/OpenVoiceOS/ovos-plugin-manager/issues/544). `get_question_solver_configs`, `get_question_solver_lang_configs` and `get_question_solver_supported_langs` raise `ValueError` when a question solver is installed. `get_question_solver_module_configs` works. It reads the group `opm.solver.config`.

## Coreference solvers

`ovos_plugin_manager.coreference` is deprecated. Write a `CoreferenceEngine` instead.

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `opm.coreference` | `coreference.find_coref_plugins` | `templates.coreference.CoreferenceSolverEngine` |

## Legacy audio service

The `AudioBackend` classes of `ovos_plugin_manager.templates.audio` are the legacy form of an audio player. Write a [media backend](api/media-backend.md) instead.

<!-- check: groups -->

| Group | Discovery function | Template class |
| :--- | :--- | :--- |
| `mycroft.plugin.audioservice` | `audio.find_audio_service_plugins` | `templates.audio.AudioBackend` |

## Other modules

| Module | Replacement |
| :--- | :--- |
| `ovos_plugin_manager.installation` | a package manager, for example `uv` |
| `ovos_plugin_manager.plugin_entry` | the discovery functions |
| `ovos_plugin_manager.hardware` | the package [ovos-hardware-helpers](https://pypi.org/project/ovos-hardware-helpers/) |

## Old entry point groups

The discovery functions also read these old group names. A plugin that is published under one of them logs a warning.

<!-- check: legacy -->

| Old group | Group to use |
| :--- | :--- |
| `ovos.plugin.gui` | `opm.gui` |
| `ovos.plugin.phal` | `opm.phal` |
| `ovos.plugin.phal.admin` | `opm.phal.admin` |
| `ovos.plugin.skill` | `opm.skill` |
| `ovos.plugin.microphone` | `opm.microphone` |
| `ovos.plugin.VAD` | `opm.VAD` |
| `ovos.plugin.g2p` | `opm.g2p` |
| `ovos.plugin.audio2ipa` | `opm.audio2ipa` |
| `mycroft.plugin.stt` | `opm.stt` |
| `mycroft.plugin.tts` | `opm.tts` |
| `mycroft.plugin.wake_word` | `opm.wake_word` |
| `neon.plugin.lang.translate` | `opm.lang.translate` |
| `neon.plugin.lang.detect` | `opm.lang.detect` |
| `neon.plugin.text` | `opm.transformer.text` |
| `neon.plugin.metadata` | `opm.transformer.metadata` |
| `neon.plugin.audio` | `opm.transformer.audio` |
| `neon.plugin.solver` | `opm.solver.question` |
| `intentbox.coreference` | `opm.coreference` |
| `intentbox.keywords` | `opm.keywords` |
| `intentbox.segmentation` | `opm.segmentation` |
| `intentbox.tokenization` | `opm.tokenization` |
| `intentbox.postag` | `opm.postag` |
| `ovos.ocp.extractor` | `opm.ocp.extractor` |

---
[← Control panel](api/control-panel.md) · [Home](index.md) · [Next →](prerelease-quirks.md)
