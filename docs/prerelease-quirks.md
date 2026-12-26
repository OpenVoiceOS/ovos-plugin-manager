# Prerelease quirks

<!-- agent-hint
covers: the behaviours of a dev alpha that differ from the last stable release, and what to do about each one
source: ovos_plugin_manager/utils/__init__.py:PluginTypes, ovos_plugin_manager/templates/media.py, ovos_plugin_manager/templates/phal.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: index.md
-->

This page lists the behaviours of a `dev` alpha that differ from the last stable release. Read it before you report a bug on an alpha. `CHANGELOG.md` lists each change by version.

## Plugin types

- The agent engine types, other than `opm.agents.memory` and `opm.agents.multimodal_adapter`, are in alphas only.
- `opm.agents.toolbox`, `opm.control_panel.page`, `opm.gui_adapter`, `opm.media.provider`, `opm.transformer.typed_slots` and `opm.vc` are in alphas only.
- The runners of `ovos_plugin_manager.transformer_services` are in alphas only.
- The `media` extra is in alphas only.

## Media backends

A backend implements `_stop`, and the template owns `stop`. It reports each `PlaybackEvent` with `report`. A backend that was written for the stable release implements `stop`. See [media backends](api/media-backend.md).

## PHAL plugins

`PHALPlugin.shutdown` removes each subscription that the base class made. A plugin removes the subscriptions that it made itself. The stable release leaves some subscriptions of the base class, for example the one of `enclosure.eyes.level`.

## Old entry point groups

The discovery functions find a VAD plugin that is published under `ovos.plugin.VAD`.

## Deprecations

The solver classes and the coreference, installation, plugin entry and hardware modules log a deprecation warning. See [deprecated parts](deprecated.md).

---
[← Deprecated parts](deprecated.md) · [Home](index.md)
