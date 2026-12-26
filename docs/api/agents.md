# Agent plugins

<!-- agent-hint
covers: the agent engine classes, their methods, AgentMessage and the persona dictionaries
source: ovos_plugin_manager/templates/agents.py, ovos_plugin_manager/agents.py, ovos_plugin_manager/persona.py
generated: no
verify: python3 docs/check_examples.py
see: agent-tools.md, ../deprecated.md
-->

Agent plugins give a persona its parts: chat, retrieval, ranking, summaries and other language tasks. Each task has its own class and its own group, as [plugin types](../plugin-types.md#agents-and-personas) lists. This page is for the author of an engine and for a program that loads one.

## A chat engine

```python
from ovos_plugin_manager.templates.agents import AgentMessage, ChatEngine, MessageRole


class EchoChat(ChatEngine):

    def continue_chat(self, messages, session_id="default", lang=None,
                      units=None, tools=None):
        return AgentMessage(role=MessageRole.ASSISTANT, content=messages[-1].content)
```

```toml
[project.entry-points."opm.agents.chat"]
my-echo-chat = "my_package:EchoChat"
```

```python
from ovos_plugin_manager.agents import load_chat_plugin

engine = load_chat_plugin("my-echo-chat")(config={})
answer = engine.get_response("hello")
```

The package has no factory for agent plugins. The program that uses an engine passes its settings dictionary to the class. Each engine has the `lang` property. It is the `lang` setting, or the language of the session. `MultimodalAdapter` and `AgentContextManager` are the exceptions: they have no `lang`. The base class of `MultimodalAdapter` also takes no settings.

## Messages

An `AgentMessage` has a `role` and a `content`. A `MessageRole` is `SYSTEM`, `DEVELOPER`, `USER`, `ASSISTANT` or `TOOL`. An assistant message that asks for tools has `tool_calls`, a list of `ToolCall(id, name, arguments)`. A tool result is a `TOOL` message with `tool_call_id` and `name`. `MultimodalAgentMessage` adds `image_content`, `audio_content` and `file_content`, each a list of base64 strings.

## ChatEngine

<!-- check: methods templates/agents.py:ChatEngine -->

| Method | Use |
| :--- | :--- |
| `continue_chat(messages, session_id='default', lang=None, units=None, tools=None)` | the plugin implements it. Return the next `AgentMessage` |
| `stream_tokens(messages, session_id='default', lang=None, units=None)` | by default, the words of the answer of `continue_chat` |
| `stream_sentences(messages, session_id='default', lang=None, units=None)` | by default, the lines of the answer |
| `get_response(utterance, session_id='default', lang=None, units=None)` | the text answer to one utterance |

An engine that can use tools sets `supports_tools = True`. Pass `ToolBox` objects, tool dictionaries in the OpenAI form, or both in `tools`. The engine turns them into one list with [`ToolBox.normalize_tools`](agent-tools.md). The three helper methods do not pass `tools`. A `continue_chat` override without `tools` or `**kwargs` logs a warning.

A `MultimodalChatEngine` extends `ChatEngine`. Its `continue_chat` takes and returns `MultimodalAgentMessage` objects. It adds `stream_chat`, and its `get_response` also takes image, audio and file content.

## Other engines

<!-- check: methods templates/agents.py:RetrievalEngine -->

| Retrieval | Use |
| :--- | :--- |
| `query(query, lang=None, k=3)` | up to `k` `(content, score)` items |

`DocumentIndexerEngine` adds `ingest_corpus(corpus)` for a list of texts. `QAIndexerEngine` adds `ingest_corpus(corpus)` for a dictionary of question to answer.

<!-- check: methods templates/agents.py:ReRankerEngine -->

| Ranking | Use |
| :--- | :--- |
| `rerank(query, options, lang=None, return_index=False)` | `(score, option)` items, or `(score, index)` |
| `select_answer(query, options, lang=None, return_index=False)` | the option of the first item of `rerank`, or its index, without the score |

<!-- check: implements templates/agents.py -->

| Class | Method that the plugin implements |
| :--- | :--- |
| `SummarizerEngine` | `summarize`, of a document |
| `ChatSummarizerEngine` | `summarize`, of a list of messages |
| `ExtractiveQAEngine` | `get_best_passage` |
| `OptionMatcherEngine` | `match_option`, which returns an option or `None` |
| `YesNoEngine` | `yes_or_no`, which returns `True`, `False` or `None` |
| `NaturalLanguageInferenceEngine` | `predict_entailment` |
| `MultimodalAdapter` | `convert`, from a multimodal message to a text message |

<!-- check: methods templates/agents.py:CoreferenceEngine -->

| Coreference | Use |
| :--- | :--- |
| `solve_corefs(text, lang)` | the plugin implements it |
| `contains_corefs(text, lang)` | the plugin implements it |
| `resolve(text, lang=None, use_memory=False)` | call the two methods above. With `use_memory`, keep what they learn |
| `set_context(pronoun, entity, lang=None)` | say what a pronoun means |
| `reset_context(lang=None)` | forget |

The `context_ttl` setting is the number of seconds that a learned entry stays. The default is 120.

## Conversation memory

A memory plugin extends `AgentContextManager`.

<!-- check: methods templates/agents.py:AgentContextManager -->

| Method | Use |
| :--- | :--- |
| `get_history(session_id)` | the messages of a session |
| `update_history(new_messages, session_id)` | add messages to a session |
| `build_conversation_context(utterance, session_id)` | the messages for the next answer. The last one is the utterance of the user |

The plugin implements all three. The `system_prompt` property reads the `system_prompt` setting.

## Personas

A persona is a dictionary that a package publishes under `opm.plugin.persona`. `ovos_plugin_manager.persona.find_persona_plugins()` returns them. This package does not read their keys. The program that runs the persona does.

---
[← Pipeline](pipeline.md) · [Home](../index.md) · [Next →](agent-tools.md)
