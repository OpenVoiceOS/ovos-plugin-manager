# Control panel pages

<!-- agent-hint
covers: the opm.control_panel.page group, the ControlPanelPage fields and the discovery helpers
source: ovos_plugin_manager/control_panel.py, ovos_plugin_manager/templates/control_panel.py
generated: no
verify: python3 docs/check_examples.py
see: ../plugin-types.md, gui-adapter.md
-->

A control panel page plugin adds a page to [ovos-control-panel](https://github.com/OpenVoiceOS/ovos-control-panel), the local web interface of a device. The entry point points at a dictionary, not a class. The group is `opm.control_panel.page`.

```toml
[project.entry-points."opm.control_panel.page"]
my-page = "my_package:PAGE"
```

```python
from ovos_plugin_manager.templates.control_panel import ControlPanelPage

PAGE: ControlPanelPage = {
    "api_version": 1,
    "id": "my-page",
    "path": "/my-page",
    "title": {"key": "nav.my_page", "label": "My page"},
    "group": "device",
    "html": "page.html",
}
```

`ControlPanelPage` is a `TypedDict`, so a type checker finds a missing or misspelled field.

## Fields

<!-- check: typeddict templates/control_panel.py:ControlPanelPage -->

| Field | Required | Content |
| :--- | :--- | :--- |
| `api_version` | yes | the version of the page contract, `1` |
| `id` | yes | a unique name of `a-z0-9-` |
| `path` | yes | where the panel serves the page. It starts with `/` |
| `title` | yes | `key` for translation and `label` in English |
| `group` | yes | a menu group of the panel, or one in `groups` |
| `html` | yes | the body: a file next to the module, or `(package, name)` |
| `heading` | no | the heading of the page |
| `order` | no | the position in the group. The default is 100 |
| `groups` | no | menu groups that the page defines |
| `needs` | no | packages of which one must be installed |
| `icon` | no | an SVG file next to the module |
| `assets` | no | a folder of files that the panel serves |
| `i18n` | no | a folder of `<lang>.json` files |
| `routes` | no | a function that adds routes |
| `uploads` | no | the routes that take a file, with the largest size of each |
| `manual` | no | a link to the technical manual. The panel accepts it and does not show it |

The panel owns this contract and checks each page. Its [page reference](https://github.com/OpenVoiceOS/ovos-control-panel/blob/dev/docs/pages.md) lists the menu groups and the meaning of each field.

## Discovery

```python
from ovos_plugin_manager.control_panel import (find_control_panel_page_plugins,
                                              load_control_panel_page_plugin)

pages = find_control_panel_page_plugins()
page = load_control_panel_page_plugin("my-page")  # or None
```

A page has no `.config` entry point.

---
[← GUI adapters](gui-adapter.md) · [Home](../index.md) · [Next →](../deprecated.md)
