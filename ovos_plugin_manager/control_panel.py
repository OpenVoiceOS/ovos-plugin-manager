"""Discovery for ``opm.control_panel.page`` plugins.

A control panel page plugin adds a page to ovos-control-panel. Like a persona,
its entry point is a description, not a class: see
:mod:`ovos_plugin_manager.templates.control_panel`.
"""
from typing import Dict, Optional

from ovos_plugin_manager.templates.control_panel import ControlPanelPage
from ovos_plugin_manager.utils import PluginTypes


def find_control_panel_page_plugins() -> Dict[str, ControlPanelPage]:
    """
    Find all installed control panel page descriptions
    @return: dict plugin names to page descriptions
    """
    from ovos_plugin_manager.utils import find_plugins
    return find_plugins(PluginTypes.CONTROL_PANEL_PAGE)


def load_control_panel_page_plugin(module_name: str) -> Optional[ControlPanelPage]:
    """
    Get the page description registered under module_name
    @param module_name: Plugin entrypoint name to load
    @return: the page description, or None if it isn't installed
    """
    from ovos_plugin_manager.utils import load_plugin
    return load_plugin(module_name, PluginTypes.CONTROL_PANEL_PAGE)
