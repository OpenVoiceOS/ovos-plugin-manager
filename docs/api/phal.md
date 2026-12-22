# PHAL — Platform/Hardware Abstraction Layer

Entry point group: **`opm.phal`**
Admin entry point group: **`opm.phal.admin`**
Template: `ovos_plugin_manager.templates.phal`

PHAL plugins are daemon threads that integrate OVOS with platform-specific hardware
(LEDs, fans, buttons, display panels, etc.). They receive bus events and can emit their
own bus messages.

---

## `PHALPlugin` base class

```python
from ovos_plugin_manager.templates.phal import PHALPlugin
```

Extends `threading.Thread` with `daemon=True`.

### Constructor

```python
PHALPlugin(bus=None, name: str = "", config: Optional[dict] = None)
```

On init the plugin automatically:
1. Reads config from `Configuration()['PHAL'][name]` (or uses `config` if provided).
2. Registers the audio event handlers listed below.
3. Calls `start()` to begin the daemon thread.

| Attribute | Type | Description |
|---|---|---|
| `bus` | `MessageBusClient` | OVOS message bus connection. |
| `name` | `str` | Plugin identifier (used in bus event namespacing). |
| `config` | `dict` | Plugin-specific configuration. |
| `log` | `Logger` | Logger instance. |

### Lifecycle

#### `run()`

Override to implement the plugin's main loop. Called automatically after `start()`.

#### `shutdown()`

Unregister all bus event handlers and stop the daemon thread. Called by OVOS on service
shutdown.

### Bus event handlers (all optional to override)

All handlers receive a `Message` argument.

#### Audio events

| Handler | Bus message |
|---|---|
| `on_record_begin` | `recognizer_loop:record_begin` |
| `on_record_end` | `recognizer_loop:record_end` |
| `on_audio_output_start` | `recognizer_loop:audio_output_start` |
| `on_audio_output_end` | `recognizer_loop:audio_output_end` |
| `on_awake` | `mycroft.awoken` |
| `on_sleep` | `recognizer_loop:sleep` |
| `on_speak` | `speak` |

### Enclosure messages

`PHALPlugin` does not subscribe to the `enclosure.*` messages. A plugin that reacts to
them creates an `EnclosureProtocolListener` from
[`ovos-ui-enclosure-protocol`](https://github.com/OpenVoiceOS/ovos-ui-enclosure-protocol)
and gives it one callback for each message:

```python
from ovos_plugin_manager.templates.phal import PHALPlugin
from ovos_ui_enclosure_protocol import EnclosureProtocolListener


class MyLeds(PHALPlugin):
    def __init__(self, bus=None, config=None):
        super().__init__(bus=bus, name="my-leds", config=config)
        self.enclosure = EnclosureProtocolListener(
            bus=self.bus, on_eyes_color=self.set_color, on_reset=self.turn_off)

    def shutdown(self):
        self.enclosure.shutdown()
        super().shutdown()
```

`PHALPlugin` already calls the audio handlers in the table above. Do not also pass
`on_record_begin`, `on_speak` or another audio callback to the listener, because each
event then reaches the plugin twice.

### Helper methods

#### `emit(msg_type: str, msg_data: Optional[dict] = None)`

Emit a bus message scoped to this plugin: `ovos.PHAL.<name>.<msg_type>`.

---

## `PHALValidator`

```python
from ovos_plugin_manager.templates.phal import PHALValidator
```

Called before a PHAL plugin is loaded. Return `False` to prevent loading
(e.g. on unsupported hardware).

```python
class PHALValidator:
    @staticmethod
    def validate(config: dict = None) -> bool:
        ...
```

Assign your validator class to `PHALPlugin.validator`:

```python
class MyPHALPlugin(PHALPlugin):
    validator = MyPHALValidator
```

The default validator returns `True` unless `config['enabled']` is explicitly `False`.

---

## `AdminPlugin` / `AdminValidator`

Identical to `PHALPlugin` / `PHALValidator` but registered under the `opm.phal.admin`
entry point. Admin plugins may run with elevated privileges.

---

## Configuration

```json
{
  "PHAL": {
    "my-phal-plugin": {
      "enabled": true,
      "some_setting": "value"
    }
  }
}
```

The `enabled` key is checked by the default `PHALValidator`. Set to `false` to disable
a plugin without uninstalling it.
