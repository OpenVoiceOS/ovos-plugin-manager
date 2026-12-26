# PHAL plugins

<!-- agent-hint
covers: the PHALPlugin, PHALValidator and AdminPlugin template classes and the bus topics they handle
source: ovos_plugin_manager/templates/phal.py, ovos_plugin_manager/phal.py
generated: no
verify: python3 docs/check_examples.py
see: ../writing-plugins.md, ../configuration.md
-->

A platform and hardware abstraction layer (PHAL) plugin connects the assistant to a device, for example to its lights or buttons. It runs as a thread and reacts to bus messages. The group is `opm.phal`, and `opm.phal.admin` for a plugin that needs more rights.

## Write a plugin

```python
from ovos_plugin_manager.templates.phal import PHALPlugin


class MyLights(PHALPlugin):

    def __init__(self, bus=None, config=None):
        self.lit = False  # set state before the base class starts the thread
        super().__init__(bus=bus, name="my-lights", config=config)

    def on_record_begin(self, message=None):
        self.lit = True

    def on_record_end(self, message=None):
        self.lit = False
```

```toml
[project.entry-points."opm.phal"]
my-lights = "my_package:MyLights"
```

The constructor `PHALPlugin(bus=None, name="", config=None)` subscribes the handlers and starts the thread. The default name comes from the class name. Without a `config`, the plugin reads `PHAL` > `<name>` from the configuration. Override `run` for work of its own.

The service `ovos-PHAL` loads the plugins. It passes the settings of the entry point name to the plugin.

## Handlers

Each handler takes the bus message and does nothing until the plugin overrides it.

<!-- check: handlers templates/phal.py:PHALPlugin -->

| Handler | Bus message |
| :--- | :--- |
| `on_record_begin` | `recognizer_loop:record_begin` |
| `on_record_end` | `recognizer_loop:record_end` |
| `on_audio_output_start` | `recognizer_loop:audio_output_start` |
| `on_audio_output_end` | `recognizer_loop:audio_output_end` |
| `on_sleep` | `recognizer_loop:sleep` |
| `on_awake` | `mycroft.awoken` |
| `on_speak` | `speak` |
| `on_reset` | `enclosure.reset` |
| `on_no_internet` | `enclosure.notify.no_internet` |
| `on_system_reset` | `enclosure.system.reset` |
| `on_system_mute` | `enclosure.system.mute` |
| `on_system_unmute` | `enclosure.system.unmute` |
| `on_system_blink` | `enclosure.system.blink` |
| `on_eyes_on` | `enclosure.eyes.on` |
| `on_eyes_off` | `enclosure.eyes.off` |
| `on_eyes_blink` | `enclosure.eyes.blink` |
| `on_eyes_narrow` | `enclosure.eyes.narrow` |
| `on_eyes_look` | `enclosure.eyes.look` |
| `on_eyes_color` | `enclosure.eyes.color` |
| `on_eyes_brightness` | `enclosure.eyes.level` |
| `on_eyes_volume` | `enclosure.eyes.volume` |
| `on_eyes_spin` | `enclosure.eyes.spin` |
| `on_eyes_timed_spin` | `enclosure.eyes.timedspin` |
| `on_eyes_reset` | `enclosure.eyes.reset` |
| `on_eyes_set_pixel` | `enclosure.eyes.setpixel` |
| `on_eyes_fill` | `enclosure.eyes.fill` |
| `on_display_reset` | `enclosure.mouth.reset` |
| `on_text` | `enclosure.mouth.text` |
| `on_display` | `enclosure.mouth.display` |
| `on_weather_display` | `enclosure.weather.display` |
| `on_talk` | `enclosure.mouth.talk` |
| `on_think` | `enclosure.mouth.think` |
| `on_listen` | `enclosure.mouth.listen` |
| `on_smile` | `enclosure.mouth.smile` |
| `on_viseme` | `enclosure.mouth.viseme` |
| `on_viseme_list` | `enclosure.mouth.viseme_list` |

The last six handlers run only while mouth events are on. The messages `enclosure.mouth.events.activate` and `enclosure.mouth.events.deactivate` turn them on and off.

`shutdown` removes the subscriptions of the handlers in this table and of the two mouth event messages. A plugin that calls `self.bus.on` removes that subscription in its own `shutdown`, and then calls `super().shutdown()`.

`emit(msg_type, msg_data=None)` sends the message `ovos.PHAL.<name>.<msg_type>`.

## Validator

The class attribute `validator` names a `PHALValidator`. The host calls `validator.validate(config)` and does not load the plugin when it returns `False`. The default returns `True` when `enabled` is `true` or is not in the settings. Each other value, `null` included, gives `False`. A plugin for one kind of device checks the device there.

```python
import os

from ovos_plugin_manager.templates.phal import PHALPlugin, PHALValidator


class MyValidator(PHALValidator):

    @staticmethod
    def validate(config=None):
        return os.path.exists("/dev/my-lights") and PHALValidator.validate(config or {})


class MyPlugin(PHALPlugin):
    validator = MyValidator
```

## Admin plugins

`AdminPlugin` and `AdminValidator` are the same classes for the group `opm.phal.admin`. The settings of an admin plugin are under `PHAL` > `admin`. A separate process of the `ovos-PHAL` package, `ovos_PHAL_admin`, loads the admin plugins. It loads one only when its settings have `"enabled": true`.

```json
{
  "PHAL": {
    "admin": {
      "my-lights": {"enabled": true}
    }
  }
}
```

`ovos_plugin_manager.phal` has `find_phal_plugins`, `find_admin_plugins` and the functions for their settings.

---
[← Skills and streams](skills-and-streams.md) · [Home](../index.md) · [Next →](gui-adapter.md)
