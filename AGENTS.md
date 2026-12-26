# ovos-plugin-manager

The library that OpenVoiceOS services use to find, configure and load plugins. It holds the entry point groups, the template classes and the factories. It holds no engine.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_plugin_manager/utils/__init__.py` | `PluginTypes`, `PluginConfigTypes`, `find_plugins`, `load_plugin`, old group names |
| `ovos_plugin_manager/utils/config.py` | settings resolution |
| `ovos_plugin_manager/templates/` | the classes that plugins extend |
| `ovos_plugin_manager/<type>.py` | discovery, helpers and factory of one plugin type |
| `ovos_plugin_manager/transformer_services.py` | the transformer runners |
| `ovos_plugin_manager/thirdparty/` | vendored code |
| `ovos_plugin_manager/version.py` | written by the release workflow |
| `test/unittests/` | the tests |
| `docs/` | one page for each topic, `docs/index.md` first |

## Test

`.github/workflows/build-tests.yml` runs `test/unittests` on each pull request, with the `test` extra and the system packages `swig` and `libssl-dev`. `.github/workflows/coverage.yml` measures coverage of the same tests.

```bash
uv venv .venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/python -m pytest test/unittests
```

## Lint

`.github/workflows/lint.yml` runs the shared lint workflow of `OpenVoiceOS/gh-automations`, which runs ruff.

```bash
uvx ruff check .
```

## Docs

After a change of a public signature, a default or a group, run this check. It compares the marked tables, the signatures, the imports and the group names in the pages with the source. It does not check the prose. It needs Python 3.11 or later.

```bash
python3 docs/check_examples.py
```

## Rules

- A new `PluginTypes` member needs a `PluginConfigTypes` member with the value `<group>.config`. `test/unittests/test_utils.py` checks this.
- Other repositories import these classes. Search the consumers before you change a public name or signature.
- Do not edit `ovos_plugin_manager/version.py` or `CHANGELOG.md`. The release workflow writes them.
- Open pull requests against `dev`, with a conventional commit title.
- A merge to `dev` publishes an alpha, unless the pull request has the label `ignore-for-release` (`.github/workflows/release_workflow.yml`).
