# GUI adapters and extensions

<!-- agent-hint
covers: the AbstractGUIPlugin and GUIExtension template classes and their factories
source: ovos_plugin_manager/gui.py, ovos_plugin_manager/templates/gui.py
generated: no
verify: python3 docs/check_examples.py
see: phal.md, control-panel.md
-->

A GUI adapter plugin draws the pages of the assistant with one technology, for example in a browser or a terminal. `ovos-gui` has no display of its own. It loads each installed adapter and sends each page to all of them. The group is `opm.gui_adapter`.

The adapter loader of `ovos-gui` is in prereleases only, so install a prerelease.

```bash
uv pip install --prerelease=allow ovos-gui
```

## Write an adapter

```python
from ovos_plugin_manager.templates.gui import AbstractGUIPlugin


class LogDisplay(AbstractGUIPlugin):

    def handle_show_text(self, skill_id, data, session_id="default"):
        print(skill_id, data)
```

```toml
[project.entry-points."opm.gui_adapter"]
my-log-display = "my_package:LogDisplay"
```

The constructor is `AbstractGUIPlugin(config, bus=None)`. A plugin overrides only the handlers that it can draw. Each other handler does nothing.

<!-- check: templates templates/gui.py:AbstractGUIPlugin -->

| Template | Handler |
| :--- | :--- |
| `"SYSTEM_idle"` | `handle_show_idle` |
| `"SYSTEM_loading"` | `handle_show_loading` |
| `"SYSTEM_status"` | `handle_show_status` |
| `"SYSTEM_error"` | `handle_show_error` |
| `"SYSTEM_text"` | `handle_show_text` |
| `"SYSTEM_image"` | `handle_show_image` |
| `"SYSTEM_animated_image"` | `handle_show_animated_image` |
| `"SYSTEM_list"` | `handle_show_list` |
| `"SYSTEM_grid"` | `handle_show_grid` |
| `"SYSTEM_table"` | `handle_show_table` |
| `"SYSTEM_html"` | `handle_show_html` |
| `"SYSTEM_url"` | `handle_show_url` |
| `"SYSTEM_audio_player"` | `handle_show_audio_player` |
| `"SYSTEM_video_player"` | `handle_show_video_player` |
| `"SYSTEM_media_player"` | `handle_show_media_player` |
| `"SYSTEM_clock"` | `handle_show_clock` |
| `"SYSTEM_timer"` | `handle_show_timer` |
| `"SYSTEM_weather"` | `handle_show_weather` |
| `"SYSTEM_map"` | `handle_show_map` |
| `"SYSTEM_confirm"` | `handle_show_confirm` |
| `"SYSTEM_select"` | `handle_show_select` |
| `"SYSTEM_face"` | `handle_show_face` |

Each handler takes `(skill_id, data, session_id="default")`. `dispatch_template` calls the handler of a template and logs an error of the handler.

<!-- check: methods templates/gui.py:AbstractGUIPlugin -->

| Hook | Called when |
| :--- | :--- |
| `on_namespace_activated(skill_id, session_id='default')` | the pages of a skill come to the front |
| `on_namespace_deactivated(skill_id, session_id='default')` | the pages of a skill close |
| `on_idle()` | the screen returns to rest |
| `on_status_event(event_name, data, session_id='default')` | a system event arrives, for example `speak` |
| `on_session_update(skill_id, data, session_id='default')` | a skill sets page data |

## Load adapters

`OVOSGUIAdapterFactory.create_all(bus=None, config=None)` builds every installed adapter and returns the list. It gives each one `config[<entry point name>]`. It logs an adapter that fails to load and continues. `ovos-gui` passes the `gui` > `adapters` section of the configuration.

```json
{
  "gui": {
    "adapters": {
      "my-log-display": {"some_key": 1}
    }
  }
}
```

## GUI extensions

`GUIExtension`, published under `opm.gui`, adds behavior for one platform, such as a home screen. `OVOSGuiFactory.create(config=None, bus=None, gui=None)` builds the one that `gui.module` names. The default is `generic`, the base class. The home screen support of `bind_homescreen` needs `homescreen_supported` in the settings and the module `ovos_gui.homescreen`.

`ovos-gui` 1.3.4 has this module and loads the extension. It needs an `ovos-plugin-manager` below 3.0.0. The `ovos-gui` 1.6 prereleases do not have this module. They load GUI adapters only.

---
[← PHAL](phal.md) · [Home](../index.md) · [Next →](control-panel.md)
