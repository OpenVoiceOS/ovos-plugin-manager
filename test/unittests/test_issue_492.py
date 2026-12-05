"""Regression tests for issue 492."""
import unittest
from unittest.mock import patch

from ovos_plugin_manager.wakewords import OVOSWakeWordFactory


class TestCreateHotwordUnknown(unittest.TestCase):
    def test_error_names_hotword(self):
        with self.assertRaises(ValueError) as ctx:
            OVOSWakeWordFactory.create_hotword(
                "no such word", config={"hotwords": {}, "listener": {}})
        self.assertEqual(str(ctx.exception), "Unknown hotword: no_such_word")

    def test_empty_entry_still_uses_default_module(self):
        cfg = {"hotwords": {"hey_x": {}}, "listener": {}}
        with patch.object(OVOSWakeWordFactory, "load_module",
                          return_value="engine") as load:
            self.assertEqual(OVOSWakeWordFactory.create_hotword("hey x", cfg),
                             "engine")
        load.assert_called_once_with("pocketsphinx", "hey_x", {})


if __name__ == "__main__":
    unittest.main()
