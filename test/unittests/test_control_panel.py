import unittest
from typing import get_type_hints
from unittest.mock import patch

from ovos_plugin_manager.utils import PluginTypes


class TestControlPanelPage(unittest.TestCase):
    PLUGIN_TYPE = PluginTypes.CONTROL_PANEL_PAGE

    def test_plugin_type(self):
        # the group ovos-control-panel and its extensions already use
        self.assertEqual(self.PLUGIN_TYPE.value, "opm.control_panel.page")

    @patch("ovos_plugin_manager.utils.find_plugins")
    def test_find_plugins(self, find_plugins):
        from ovos_plugin_manager.control_panel import find_control_panel_page_plugins
        find_control_panel_page_plugins()
        find_plugins.assert_called_once_with(self.PLUGIN_TYPE)

    @patch("ovos_plugin_manager.utils.load_plugin")
    def test_load_plugin(self, load_plugin):
        from ovos_plugin_manager.control_panel import load_control_panel_page_plugin
        load_control_panel_page_plugin("mark1")
        load_plugin.assert_called_once_with("mark1", self.PLUGIN_TYPE)

    def test_template_fields(self):
        from ovos_plugin_manager.templates.control_panel import ControlPanelPage
        self.assertEqual(ControlPanelPage.__required_keys__,
                         {"api_version", "id", "path", "title", "group", "html"})
        self.assertEqual(ControlPanelPage.__optional_keys__,
                         {"heading", "order", "groups", "needs", "icon", "assets",
                          "i18n", "routes", "uploads", "manual"})
        # every field has a type, so a type checker and an agent can read it
        self.assertEqual(set(get_type_hints(ControlPanelPage)),
                         ControlPanelPage.__required_keys__ | ControlPanelPage.__optional_keys__)

    def test_page_is_a_plain_dict(self):
        from ovos_plugin_manager.templates.control_panel import ControlPanelPage
        page: ControlPanelPage = {
            "api_version": 1,
            "id": "network",
            "path": "/network",
            "title": {"key": "nav.network", "label": "Network"},
            "group": "everyday",
            "html": "page.html",
        }
        self.assertIs(type(page), dict)
