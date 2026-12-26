# OVOS Plugin Manager documentation

<!-- agent-hint
covers: the reading order of the documentation pages
source: ovos_plugin_manager/utils/__init__.py:PluginTypes
generated: no
verify: python3 docs/check_examples.py
see: plugin-types.md, ../README.md
-->

OPM finds and loads the plugins of OpenVoiceOS. It knows 65 entry point groups, deprecated ones included.

## Quickstart

Some features on these pages are in prereleases only, so install a prerelease. The [README](../README.md#install) lists those parts and the extras.

```bash
uv pip install --prerelease=allow ovos-plugin-manager
```

```python
from ovos_plugin_manager.stt import find_stt_plugins

print(sorted(find_stt_plugins()))  # the names of the installed STT plugins
```

## Pages

Read the pages in this order.

| Page | What you get |
| :--- | :--- |
| [Plugin types](plugin-types.md) | the group, discovery function and class of each type |
| [Configuration](configuration.md) | what each factory reads and how settings merge |
| [Writing a plugin](writing-plugins.md) | a plugin from class to entry point |
| [Speech to text](api/stt.md) | the STT classes and helpers |
| [Text to speech](api/tts.md) | the TTS classes, cache settings and voices |
| [Wake words](api/wake-word.md) | the hotword classes and the `hotwords` section |
| [Voice activity detection](api/vad.md) | the VAD class and its settings |
| [Microphone](api/microphone.md) | the audio source class |
| [Language](api/language.md) | the detection and translation classes |
| [Voice cloning](voice-clone.md) | the audio to audio voice class |
| [Text analysis](api/text-analysis.md) | phonemes, keywords, tokens, triples and embeddings |
| [Transformers](api/transformers.md) | writing and running the chains |
| [Pipeline](api/pipeline.md) | intent matching plugins |
| [Agents](api/agents.md) | the agent engine classes |
| [Agent tools](api/agent-tools.md) | tools that an agent can call |
| [Media providers](api/media-provider.md) | catalog search plugins |
| [Media backends](api/media-backend.md) | the player contract |
| [Skills and streams](api/skills-and-streams.md) | skill plugins and stream extractors |
| [PHAL](api/phal.md) | hardware plugins and their bus messages |
| [GUI adapters](api/gui-adapter.md) | display plugins |
| [Control panel pages](api/control-panel.md) | pages for the web interface |
| [Deprecated parts](deprecated.md) | what replaces each old part |
| [Prerelease quirks](prerelease-quirks.md) | how an alpha differs from the stable release |
