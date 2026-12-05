"""Regression tests for issue 491."""
import unittest
from unittest.mock import patch

from ovos_plugin_manager.utils.config import load_plugin_configs


class TestLoadPluginConfigsNoConfig(unittest.TestCase):
    def test_unknown_plugin_normalized(self):
        self.assertEqual(
            load_plugin_configs("no-such-plugin", normalize_language_keys=True), {})

    def test_unknown_plugin_not_normalized_unchanged(self):
        self.assertIsNone(load_plugin_configs("no-such-plugin"))

    def test_keys_still_normalized(self):
        with patch("ovos_plugin_manager.utils.config.load_plugin",
                   return_value={"en_us": [1]}):
            self.assertEqual(
                load_plugin_configs("p", normalize_language_keys=True),
                {"en-US": [1]})


if __name__ == "__main__":
    unittest.main()
