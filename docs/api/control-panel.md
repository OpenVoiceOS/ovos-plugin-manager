# Control Panel Page Plugins

**Entry point group:** `opm.control_panel.page`
**Template:** `ovos_plugin_manager.templates.control_panel`

A control panel page plugin (a *panel extension*) adds a page to
[ovos-control-panel](https://github.com/OpenVoiceOS/ovos-control-panel), the local web UI
for OpenVoiceOS devices. It is for what a skill's or plugin's `controlpanel.json` cannot
say: a drawing editor, a live preview, a flow of its own. A package that only needs a
settings form or a few buttons keeps to `controlpanel.json`.

Like a persona, a page is a description, not a class: the entry point points at a `dict`.

```toml
[project.entry-points."opm.control_panel.page"]
mark1 = "ovos_control_panel_mark1:PAGE"
```

---

## `ControlPanelPage`

```python
from ovos_plugin_manager.templates.control_panel import ControlPanelPage

PAGE: ControlPanelPage = {
    "api_version": 1,
    "id": "network",
    "path": "/network",
    "title": {"key": "nav.network", "label": "Network"},
    "group": "everyday",
    "needs": ["ovos-PHAL-plugin-network-manager"],
    "icon": "icon.svg",
    "html": "page.html",
    "i18n": "i18n",
    "routes": routes,
}
```

`ControlPanelPage` is a `TypedDict`: the panel still reads a plain `dict`, and annotating
`PAGE` with it lets a type checker catch a missing or misspelled field.

| Field | Required | What it is |
|---|---|---|
| `api_version` | yes | The version of the page contract the page is written for (now `1`). |
| `id` | yes | Unique, lowercase, `a-z0-9-`. |
| `path` | yes | Where the page is served. Starts with `/`. |
| `title` | yes | `{"key": ..., "label": ...}`: an i18n key and the English text, for the menu and window title. |
| `group` | yes | The menu group: one of the panel's own (`everyday`, `library`, `music`, `voice`, `understanding`, `device`, `screen`, `maintenance`) or one in `groups`. |
| `html` | yes | The page's body: a file next to the page's module, or `(package, name)`. |
| `heading` | no | The page's heading, when it should say more than the menu does. |
| `order` | no | Position within the group, lowest first. Default 100. |
| `groups` | no | Menu groups the page defines. |
| `needs` | no | Packages that make the page work; any one is enough. Without them the page leaves the menu. |
| `icon` | no | An SVG file next to the module, used as a mask in the menu's colour. |
| `assets` | no | A folder of files served under `/pages/<id>/`. |
| `i18n` | no | A folder of `<lang>.json` files with the page's own texts. |
| `routes` | no | A function that adds the page's own API routes. |
| `uploads` | no | Routes of the page's own that take an upload: `{path: largest body in bytes}`. |
| `manual` | no | A link to the page's section of the technical manual. |

The control panel owns this contract and validates every page it loads: its
[docs/pages.md](https://github.com/OpenVoiceOS/ovos-control-panel/blob/dev/docs/pages.md)
is the full reference. A page whose description is broken is left out of the menu and named
in the panel's log; it never stops the panel from starting.

## Discovery

```python
from ovos_plugin_manager.control_panel import (
    find_control_panel_page_plugins, load_control_panel_page_plugin)

find_control_panel_page_plugins()     # {"mark1": {...}, "network": {...}}
load_control_panel_page_plugin("mark1")  # the page description, or None
```

There is no `.config` entry point: like a persona, a page description is its own
configuration.

---

[← Media Provider](media-provider.md) · [Home](../index.md)
