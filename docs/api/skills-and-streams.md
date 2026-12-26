# Skills and stream extractors

<!-- agent-hint
covers: the skill plugin helpers, the skill directories and the OCP stream extractor template class
source: ovos_plugin_manager/skills.py, ovos_plugin_manager/ocp.py, ovos_plugin_manager/templates/ocp.py
generated: no
verify: python3 docs/check_examples.py
see: media-provider.md, ../plugin-types.md
-->

This page covers two small plugin types: skills that a package publishes, and stream extractors, which turn a page address into an address that a player can open.

## Skills

A skill plugin is published under `opm.skill`. The skill class comes from `ovos-workshop`.

<!-- check: functions skills.py -->

| Function | Result |
| :--- | :--- |
| `find_skill_plugins()` | skill identifier to class |
| `load_skill_plugins(*args, **kwargs)` | build each skill with these arguments |
| `get_installed_skill_ids(conf=None)` | the identifiers of the plugin skills and of the skill folders |
| `get_skill_directories(conf=None)` | the folders that hold skill folders |
| `get_default_skills_directory(conf=None)` | the folder where a skill folder is written |

A skill folder has an `__init__.py`. The folders come from the XDG data folders, with the name `skills.directory` (default `skills`), and from `skills.extra_directories`. `skills.directory_override` is deprecated.

## Stream extractors

A stream extractor is published under `opm.ocp.extractor`. It handles an address with a stream extractor identifier (SEI) in front, as in `youtube//https://...`, or any address that it accepts.

```python
from ovos_utils import classproperty

from ovos_plugin_manager.templates.ocp import OCPStreamExtractor


class MyExtractor(OCPStreamExtractor):

    @classproperty
    def supported_seis(cls):
        return ["mysite"]

    def extract_stream(self, uri, video=True):
        return {"uri": uri.removeprefix("mysite//")}
```

<!-- check: methods templates/ocp.py:OCPStreamExtractor -->

| Member | Use |
| :--- | :--- |
| `supported_seis` | the identifiers that the plugin handles |
| `validate_uri(uri)` | by default, `True` for an address with one of those identifiers |
| `extract_stream(uri, video=True)` | the plugin implements it. Return a dictionary with `uri` |
| `runtime_requirements` | the plugin needs internet access at run time |

The constructor is `OCPStreamExtractor(ocp_settings=None)`.

```python
from ovos_plugin_manager.ocp import load_stream_extractors

meta = load_stream_extractors().extract_stream("mysite//https://example.com/a")
```

`load_stream_extractors` builds each installed extractor once. `extract_stream` first follows the identifiers, one after the other. Then it offers the last address to each extractor. Without a match it returns `{"uri": address}`. An extractor that fails is logged and skipped.

---
[← Media backends](media-backend.md) · [Home](../index.md) · [Next →](phal.md)
