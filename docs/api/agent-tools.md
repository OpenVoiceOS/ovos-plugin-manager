# Agent tools

<!-- agent-hint
covers: the ToolBox and AgentTool classes, validation and the tool messages of the bus
source: ovos_plugin_manager/templates/agent_tools.py, ovos_plugin_manager/persona.py
generated: no
verify: python3 docs/check_examples.py
see: agents.md, ../writing-plugins.md
-->

A tool is a function that an agent can call, with a typed input and output. A `ToolBox` plugin groups tools and answers calls, directly or on the bus. The group is `opm.agents.toolbox`.

## Write a toolbox

```python
from pydantic import Field

from ovos_plugin_manager.templates.agent_tools import (AgentTool, ToolArguments,
                                                       ToolBox, ToolOutput)


class AddArgs(ToolArguments):
    a: int = Field(..., description="First number.")
    b: int = Field(..., description="Second number.")


class AddOutput(ToolOutput):
    total: int


class Calculator(ToolBox):

    def __init__(self, config=None, bus=None):
        super().__init__(toolbox_id="my-calculator", config=config, bus=bus)

    def discover_tools(self):
        return [AgentTool(name="add", description="Add two numbers.",
                          argument_schema=AddArgs, output_schema=AddOutput,
                          tool_call=lambda args: AddOutput(total=args.a + args.b))]
```

```toml
[project.entry-points."opm.agents.toolbox"]
my-calculator = "my_package:Calculator"
```

```python
result = Calculator().call_tool("add", {"a": 1, "b": 2})
```

`find_toolbox_plugins` in `ovos_plugin_manager.persona` returns the installed toolboxes.

## ToolBox

<!-- check: methods templates/agent_tools.py:ToolBox -->

| Member | Use |
| :--- | :--- |
| `discover_tools()` | the plugin implements it. Return the `AgentTool` list |
| `call_tool(name, tool_kwargs)` | check the input, run the tool and check the output |
| `get_tool(name)` | one tool. It runs discovery again when the name is unknown |
| `refresh_tools()` | run discovery again |
| `bind(bus)` | answer the bus messages |
| `unbind()` | stop answering |
| `tool_json_list` | name, description and the two JSON schemas of each tool |
| `openai_tools` | the same tools in the OpenAI form |
| `tools_to_openai_spec(tool_json_list)` | convert a list of that shape |
| `normalize_tools(tools)` | convert toolboxes, dictionaries or a list of both into one list |

The constructor runs `discover_tools`. When that fails, the toolbox tries again at the first lookup.

`call_tool` raises `ValueError` for an unknown tool or for an input that does not match the schema. It raises `RuntimeError` when the input is neither a dictionary nor a `ToolArguments` object, when the tool fails or when its output is wrong.

## Bus messages

<!-- check: source templates/agent_tools.py -->

| Message | Data | Answer |
| :--- | :--- | :--- |
| `ovos.persona.tools.discover` | none | `tools` and `toolbox_id` |
| `ovos.persona.tools.call` | `toolbox_id`, `name`, `kwargs` | `result` or `error` |

A toolbox ignores a call with another `toolbox_id`. It also answers `ovos.persona.tools.<toolbox_id>.call`, the form with the identifier in the message type. Each answer is the response message of the request and names the `toolbox_id`.

The `error` text contains the exception class name and its message. If the tool itself raises, the bus reports that exception (for example, `KeyError: 'missing'`). Direct callers of `call_tool` still get a `RuntimeError` with the original exception as its cause.

---
[← Agent plugins](agents.md) · [Home](../index.md) · [Next →](media-provider.md)
