# Copyright 2024, OpenVoiceOS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Extended unit tests for ovos_plugin_manager.templates.phal.PHALPlugin."""

import unittest
from unittest.mock import MagicMock, patch

from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus

from ovos_plugin_manager.templates.phal import AdminPlugin, PHALPlugin


def _make_plugin(name: str = "test-phal") -> PHALPlugin:
    """Create a PHALPlugin instance with a mocked bus and no thread start."""
    bus: MagicMock = MagicMock()
    with patch("ovos_plugin_manager.templates.phal.get_mycroft_bus", return_value=bus), \
         patch("ovos_plugin_manager.templates.phal.Configuration", return_value={}), \
         patch.object(PHALPlugin, "start"):
        plugin = PHALPlugin(bus=bus, name=name, config={})
    return plugin


class TestPHALPluginRuntimeRequirements(unittest.TestCase):
    """Tests for PHALPlugin.runtime_requirements."""

    def test_runtime_requirements_no_internet(self) -> None:
        """runtime_requirements declares no internet required."""
        reqs = PHALPlugin.runtime_requirements
        self.assertFalse(reqs.internet_before_load)
        self.assertFalse(reqs.requires_internet)

    def test_runtime_requirements_no_network(self) -> None:
        """runtime_requirements declares no network required."""
        reqs = PHALPlugin.runtime_requirements
        self.assertFalse(reqs.network_before_load)
        self.assertFalse(reqs.requires_network)

    def test_runtime_requirements_fallbacks_allowed(self) -> None:
        """runtime_requirements allows no-internet and no-network fallbacks."""
        reqs = PHALPlugin.runtime_requirements
        self.assertTrue(reqs.no_internet_fallback)
        self.assertTrue(reqs.no_network_fallback)


CORE_EVENTS = {
    "recognizer_loop:record_begin": "on_record_begin",
    "recognizer_loop:record_end": "on_record_end",
    "recognizer_loop:sleep": "on_sleep",
    "recognizer_loop:audio_output_start": "on_audio_output_start",
    "recognizer_loop:audio_output_end": "on_audio_output_end",
    "mycroft.awoken": "on_awake",
    "speak": "on_speak",
}


class TestPHALPluginSubscriptions(unittest.TestCase):
    """The base wires the core events and nothing from the enclosure protocol."""

    def test_only_core_events_are_wired(self) -> None:
        """Construction subscribes to the seven core events only."""
        plugin = _make_plugin()
        wired = {c.args[0]: c.args[1].__name__ for c in plugin.bus.on.call_args_list}
        self.assertEqual(wired, CORE_EVENTS)
        self.assertEqual(plugin.bus.on.call_count, len(CORE_EVENTS))

    def test_core_handlers_do_nothing_by_default(self) -> None:
        """Every core handler can be called with no message."""
        plugin = _make_plugin()
        for name in CORE_EVENTS.values():
            with self.subTest(handler=name):
                self.assertIsNone(getattr(plugin, name)())

    def test_subclass_method_named_like_an_enclosure_handler_is_not_wired(self) -> None:
        """An ``on_reset`` method of a plugin is its own: no message calls it."""
        class Plugin(PHALPlugin):
            on_reset = MagicMock()

        bus = FakeBus()
        with patch("ovos_plugin_manager.templates.phal.Configuration", return_value={}):
            Plugin(bus=bus, name="test-phal", config={})
        bus.emit(Message("enclosure.reset"))
        Plugin.on_reset.assert_not_called()

    def test_no_enclosure_attributes(self) -> None:
        """The enclosure handlers and the mouth-event switch are gone."""
        left = [n for n in dir(PHALPlugin)
                if n.startswith(("on_eyes_", "on_system_", "_on_mouth_"))
                or n in ("register_enclosure_namespace", "mouth_events_active",
                         "on_reset", "on_no_internet", "on_display_reset",
                         "on_text", "on_display", "on_weather_display",
                         "on_talk", "on_think", "on_listen", "on_smile",
                         "on_viseme", "on_viseme_list")]
        self.assertEqual(left, [])


class TestPHALPluginLifecycle(unittest.TestCase):
    """Tests for run and shutdown."""

    def test_run_does_not_raise(self) -> None:
        _make_plugin().run()

    def test_shutdown_removes_the_core_handlers(self) -> None:
        """shutdown removes each (topic, handler) pair and clears _running."""
        plugin = _make_plugin()
        wired = plugin.bus.on.call_args_list
        plugin.shutdown()
        self.assertFalse(plugin._running)
        self.assertEqual(plugin.bus.remove.call_args_list, wired)


class TestAdminPluginExtended(unittest.TestCase):
    """Tests for AdminPlugin (inherits PHALPlugin)."""

    def test_admin_plugin_runtime_requirements(self) -> None:
        """AdminPlugin inherits runtime_requirements from PHALPlugin."""
        reqs = AdminPlugin.runtime_requirements
        self.assertFalse(reqs.requires_internet)


if __name__ == "__main__":
    unittest.main()
