"""Regression tests for issue 494."""
import unittest
from unittest.mock import patch

import ovos_plugin_manager.utils as utils


class TestFindPluginsDebugLog(unittest.TestCase):
    def test_loaded_entry_point_logged(self):
        class EP:
            name = "fake"

            def load(self):
                return object

        calls = []
        with patch.object(utils, "_iter_entrypoints", lambda plug: [EP()]), \
                patch.object(utils.LOG, "debug",
                             lambda m, *a, **k: calls.append(m)):
            self.assertEqual(list(utils.find_plugins("ovos.plugin.tts")), ["fake"])
        self.assertEqual(calls, ["Loaded plugin entry point fake"])


if __name__ == "__main__":
    unittest.main()
