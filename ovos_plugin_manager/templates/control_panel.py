"""Template for ``opm.control_panel.page`` plugins.

A control panel page plugin -- a *panel extension* -- adds a page to
`ovos-control-panel <https://github.com/OpenVoiceOS/ovos-control-panel>`_,
OpenVoiceOS' local web UI. It is used for what a skill's or plugin's
``controlpanel.json`` cannot say: a drawing editor, a live preview, a flow of
its own.

Like a persona, a page is not a class to instantiate but a description: a
``dict`` registered under the ``opm.control_panel.page`` entry point group::

    [project.entry-points."opm.control_panel.page"]
    mark1 = "ovos_control_panel_mark1:PAGE"

:class:`ControlPanelPage` describes that dict, so a page can be type-checked
and its fields found from OPM::

    from ovos_plugin_manager.templates.control_panel import ControlPanelPage

    PAGE: ControlPanelPage = {
        "api_version": 1,
        "id": "network",
        "path": "/network",
        "title": {"key": "nav.network", "label": "Network"},
        "group": "everyday",
        "html": "page.html",
    }

The control panel owns the contract and validates every page it loads; its
``docs/pages.md`` ("The page description") is the full reference, including
what each field may hold. A page whose description is broken is left out of
the panel's menu and named in its log, and never stops the panel from starting.
"""
from typing import Any, Callable, Dict, List, Tuple, TypedDict, Union

#: The versions of the page contract described here.
CONTROL_PANEL_PAGE_API_VERSIONS = (1,)

#: A file next to the page's module, or ``(package, name)`` for one elsewhere.
PageResource = Union[str, Tuple[str, str]]


class PageText(TypedDict):
    """A text the page shows: an i18n key and its English text."""
    key: str
    label: str


class _RequiredPageFields(TypedDict):
    api_version: int
    """The version of the page contract the page is written for."""
    id: str
    """Unique, lowercase ``a-z0-9-``; settings and logs refer to the page by it."""
    path: str
    """Where the page is served, starting with ``/``."""
    title: PageText
    """Used in the menu and the window title."""
    group: str
    """The menu group: one of the panel's own or one in :attr:`ControlPanelPage.groups`."""
    html: PageResource
    """The page's body, wrapped in the panel's header and menu."""


class ControlPanelPage(_RequiredPageFields, total=False):
    """The description of an ``opm.control_panel.page`` plugin.

    The fields of :class:`_RequiredPageFields` are required, the ones below
    optional.
    """
    heading: PageText
    """The page's heading, when it should say more than the menu does."""
    order: int
    """Position within the group, lowest first (default 100)."""
    groups: List[Dict[str, Any]]
    """Menu groups the page defines, when none of the panel's own fit."""
    needs: List[str]
    """Packages that make the page work; any one is enough. Without them it leaves the menu."""
    icon: str
    """An SVG file next to the page's module, used as a mask in the menu's colour."""
    assets: PageResource
    """A folder of files served under ``/pages/<id>/``."""
    i18n: str
    """A folder of ``<lang>.json`` files with the page's own texts."""
    routes: Callable[[Any], None]
    """A function that adds the page's own API routes."""
    uploads: Dict[str, int]
    """Routes of the page's own that take an upload, with the largest body each may take."""
    manual: str
    """A link to the page's section of the technical manual."""
