# OVOS Plugin Manager

<!-- agent-hint
covers: what the package does, how to install it and one quickstart
source: pyproject.toml, ovos_plugin_manager/stt.py:OVOSSTTFactory, ovos_plugin_manager/utils/__init__.py:find_plugins
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

`ovos-plugin-manager` (OPM) finds, configures and loads the plugins of OpenVoiceOS. A plugin is a package that publishes a class or a dictionary under a Python entry point. OPM defines the classes that plugins extend: speech to text, text to speech, wake words, transformers, pipeline stages, agents, media and more.

![OPM architecture diagram](https://github.com/OpenVoiceOS/ovos-plugin-manager/assets/33701864/8c939267-42fc-4377-bcdb-f7df65e73252)

## Install

The agent engine types, agent toolboxes, transformer runners and typed slots transformers are in prereleases only. Media providers, voice cloning, control panel pages and GUI adapters are in prereleases only too, so install a prerelease.

```bash
uv pip install --prerelease=allow ovos-plugin-manager
```

Media provider plugins also need the `media` extra.

```bash
uv pip install --prerelease=allow "ovos-plugin-manager[media]"
```

## Quickstart

OPM holds no engines. Install a plugin package, then find it and build it.

```python
from ovos_plugin_manager.stt import OVOSSTTFactory, find_stt_plugins

print(sorted(find_stt_plugins()))  # the names of the installed STT plugins

stt = OVOSSTTFactory.create({"stt": {"module": "my-stt"}})  # one of those names
```

`OVOSSTTFactory.create()` without an argument reads the `stt` section of your OpenVoiceOS configuration.

## Documentation

| Page | Content |
| :--- | :--- |
| [Plugin types](docs/plugin-types.md) | each entry point group, its discovery function and class |
| [Configuration](docs/configuration.md) | the sections that the factories read |
| [Writing a plugin](docs/writing-plugins.md) | class, entry point and settings |
| [Speech to text](docs/api/stt.md) | STT and streaming STT |
| [Text to speech](docs/api/tts.md) | TTS, streaming TTS and voices |
| [Wake words](docs/api/wake-word.md) | hotword engines and verifiers |
| [Voice activity detection](docs/api/vad.md) | VAD engines |
| [Microphone](docs/api/microphone.md) | audio sources |
| [Language](docs/api/language.md) | detection and translation |
| [Voice cloning](docs/voice-clone.md) | audio to audio voice change |
| [Text analysis](docs/api/text-analysis.md) | phonemes, keywords, tokens, embeddings |
| [Transformers](docs/api/transformers.md) | the chains of the voice pipeline |
| [Pipeline](docs/api/pipeline.md) | intent matching stages |
| [Agents](docs/api/agents.md) | chat, retrieval, ranking and memory engines |
| [Agent tools](docs/api/agent-tools.md) | toolboxes |
| [Media providers](docs/api/media-provider.md) | catalog search |
| [Media backends](docs/api/media-backend.md) | players |
| [Skills and streams](docs/api/skills-and-streams.md) | skill plugins and stream extractors |
| [PHAL](docs/api/phal.md) | device integration |
| [GUI adapters](docs/api/gui-adapter.md) | display plugins |
| [Control panel pages](docs/api/control-panel.md) | pages of the web interface |
| [Deprecated parts](docs/deprecated.md) | what new code does not use |
| [Prerelease quirks](docs/prerelease-quirks.md) | how an alpha differs from the stable release |
| [OVOS technical manual: Plugin Manager](https://openvoiceos.github.io/beta-technical-manual/plugin-manager/) | how OpenVoiceOS discovers and loads plugins |

## Related projects

- [ovos-core](https://github.com/OpenVoiceOS/ovos-core) loads pipeline and transformer plugins.
- [ovos-audio](https://github.com/OpenVoiceOS/ovos-audio) loads TTS plugins.
- [ovos-dinkum-listener](https://github.com/OpenVoiceOS/ovos-dinkum-listener) loads microphone, VAD, wake word and STT plugins.

## Credits

`ovos_plugin_manager/thirdparty/sr.py` comes from [speech_recognition](https://github.com/Uberi/speech_recognition). `ovos_plugin_manager/thirdparty/solvers.py` has the copyright of Neongecko.com Inc. under the BSD-3 license.

## License

Apache License 2.0. See [LICENSE](LICENSE).
