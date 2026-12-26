# Pipeline plugins

<!-- agent-hint
covers: the PipelinePlugin and ConfidenceMatcherPipeline template classes, IntentHandlerMatch and the pipeline factory
source: ovos_plugin_manager/pipeline.py, ovos_plugin_manager/templates/pipeline.py
generated: no
verify: python3 docs/check_examples.py
see: transformers.md, ../configuration.md
-->

A pipeline plugin matches an utterance to a handler. `ovos-core` asks the pipeline plugins in the order that its configuration gives. This page is for the author of such a plugin. The group is `opm.pipeline`.

## Write a plugin

```python
from ovos_plugin_manager.templates.pipeline import IntentHandlerMatch, PipelinePlugin


class Ping(PipelinePlugin):

    def match(self, utterances, lang, message):
        if "ping" in utterances:
            return IntentHandlerMatch(match_type="my-skill:ping", match_data={},
                                      skill_id="my-skill", utterance="ping",
                                      lang=lang)
        return None
```

```toml
[project.entry-points."opm.pipeline"]
my-ping-pipeline = "my_package:Ping"
```

`match` returns an `IntentHandlerMatch` or `None`.

<!-- check: dataclass templates/pipeline.py:IntentHandlerMatch -->

| Field of `IntentHandlerMatch` | Content |
| :--- | :--- |
| `match_type` | the message type of the handler |
| `match_data` | the data of the match, for example slot values |
| `skill_id` | the skill that owns the handler |
| `utterance` | the utterance that matched |
| `updated_session` | a changed session, when the plugin changes it |
| `lang` | the language of the match |

## Confidence levels

A plugin with three confidence levels extends `ConfidenceMatcherPipeline` and implements the three methods. Its `match` asks them in this order.

<!-- check: methods templates/pipeline.py:ConfidenceMatcherPipeline -->

| Method | Level |
| :--- | :--- |
| `match_high(utterances, lang, message)` | high |
| `match_medium(utterances, lang, message)` | medium |
| `match_low(utterances, lang, message)` | low |

The configuration of `ovos-core` names each level as `<entry point name>-high`, `-medium` or `-low`. A plugin without levels has the entry point name alone.

## Factory

<!-- check: source pipeline.py -->

| `OVOSPipelineFactory` method | Result |
| :--- | :--- |
| `get_installed_pipeline_ids` | the entry point names |
| `get_installed_pipeline_matcher_ids` | the names with their confidence levels |
| `load_plugin` | one plugin, built with a bus and its settings |

`load_plugin(pipe_id, bus=None, config=None)` reads the settings from `intents` > `<pipe_id>` when `config` is empty. It raises `ValueError` for an unknown name. A plugin without a bus gets a `FakeBus`.

```json
{
  "intents": {
    "my-ping-pipeline": {"some_key": 1}
  }
}
```

---
[← Transformers](transformers.md) · [Home](../index.md) · [Next →](agents.md)
