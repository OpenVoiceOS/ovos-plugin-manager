import unittest
from unittest.mock import patch

from ovos_bus_client.message import Message
from ovos_utils.fakebus import FakeBus


class TestPHALShutdownHandlerLeak(unittest.TestCase):
    """Regression tests for PHALPlugin.shutdown() removing exactly the
    handlers it registered on the bus.

    Bus listener removal is an identity check on the handler, so a
    `bus.remove()` call with a different callable, or no call at all for a
    topic, leaves a listener that keeps reacting to events after
    `shutdown()`.
    """

    @patch("ovos_plugin_manager.templates.phal.Configuration", return_value={})
    def _make_plugin(self, mock_cfg, bus, name="test-phal"):
        from ovos_plugin_manager.templates.phal import PHALPlugin
        with patch.object(PHALPlugin, "start"):
            plugin = PHALPlugin(bus=bus, name=name, config={})
        return plugin

    def test_shutdown_removes_every_registered_listener(self):
        bus = FakeBus()
        plugin = self._make_plugin(bus=bus)

        self.assertTrue(len(plugin._registered_handlers) > 0)
        for topic, _handler in plugin._registered_handlers:
            self.assertGreaterEqual(len(bus.ee.listeners(topic)), 1,
                                     f"handler for {topic} was not registered on the bus")

        plugin.shutdown()

        for topic, _handler in plugin._registered_handlers:
            self.assertEqual(len(bus.ee.listeners(topic)), 0,
                              f"a listener for {topic} survived shutdown()")

    def test_shutdown_stops_dispatch_for_named_signatures(self):
        from ovos_plugin_manager.templates.phal import PHALPlugin
        bus = FakeBus()
        with patch.object(PHALPlugin, "on_record_begin") as mock_begin, \
                patch.object(PHALPlugin, "on_audio_output_end") as mock_end:
            plugin = self._make_plugin(bus=bus)

            bus.emit(Message("recognizer_loop:record_begin"))
            bus.emit(Message("recognizer_loop:audio_output_end"))
            self.assertTrue(mock_begin.called)
            self.assertTrue(mock_end.called)
            mock_begin.reset_mock()
            mock_end.reset_mock()

            plugin.shutdown()

            bus.emit(Message("recognizer_loop:record_begin"))
            bus.emit(Message("recognizer_loop:audio_output_end"))
            self.assertFalse(mock_begin.called,
                              "on_record_begin still fires after shutdown()")
            self.assertFalse(mock_end.called,
                              "on_audio_output_end still fires after shutdown()")

    def test_shutdown_does_not_affect_other_instance(self):
        bus = FakeBus()
        plugin_a = self._make_plugin(bus=bus, name="phal-a")
        plugin_b = self._make_plugin(bus=bus, name="phal-b")

        counts_before = {topic: len(bus.ee.listeners(topic))
                          for topic, _h in plugin_b._registered_handlers}

        plugin_a.shutdown()

        for topic, _handler in plugin_b._registered_handlers:
            # plugin_a's own listener for this shared topic is gone, but
            # plugin_b's must still be there
            self.assertEqual(len(bus.ee.listeners(topic)), counts_before[topic] - 1,
                              f"shutting down plugin_a removed plugin_b's "
                              f"listener for {topic}")


if __name__ == "__main__":
    unittest.main()
