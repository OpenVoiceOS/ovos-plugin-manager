import json
import os
from typing import Dict, Optional, Type

from ovos_plugin_manager.templates.tts import TTS, TTSContext, TTSValidator, TextToSpeechCache, ConcatTTS
from ovos_plugin_manager.utils import PluginTypes, PluginConfigTypes
from ovos_utils.log import LOG
from ovos_utils.xdg_utils import xdg_data_home
from hashlib import md5


def find_tts_plugins() -> Dict[str, Type[TTS]]:
    """Map the name of each installed TTS plugin to its class."""
    from ovos_plugin_manager.utils import find_plugins
    return find_plugins(PluginTypes.TTS)


def load_tts_plugin(module_name: str) -> Type[TTS]:
    """Return the class of TTS plugin `module_name`, or None when it is not installed."""
    from ovos_plugin_manager.utils import load_plugin
    return load_plugin(module_name, PluginTypes.TTS)


def get_tts_configs() -> dict:
    """
    Get a dict of plugin names to valid TTS configuration
    @return: dict plugin name to dict of str lang to list of dict valid configs
    """
    from ovos_plugin_manager.utils.config import load_configs_for_plugin_type
    return load_configs_for_plugin_type(PluginTypes.TTS)


def get_tts_module_configs(module_name: str) -> dict:
    """Map each language of plugin `module_name` to its configurations, in ascending ``priority`` order (default 60)."""
    from ovos_plugin_manager.utils.config import load_plugin_configs
    configs = load_plugin_configs(module_name, PluginConfigTypes.TTS)
    # let's sort by priority key
    for k, v in configs.items():
        configs[k] = sorted(v, key=lambda c: c.get("priority", 60))
    return configs


def get_tts_lang_configs(lang: str, include_dialects: bool = False) -> dict:
    """Map each TTS plugin to its configurations for `lang`.

    With `include_dialects`, configurations for other dialects are included (en-GB for lang=en-US).
    """
    from ovos_plugin_manager.utils.config import get_plugin_language_configs
    return get_plugin_language_configs(PluginTypes.TTS, lang, include_dialects)


def get_tts_supported_langs() -> dict:
    """Map each language to the TTS plugins that support it."""
    from ovos_plugin_manager.utils.config import get_plugin_supported_languages
    return get_plugin_supported_languages(PluginTypes.TTS)


def get_tts_config(config: dict = None, module: str = None) -> dict:
    """Get relevant configuration for factory methods
    @param config: global Configuration OR plugin class-specific configuration
    @param module: TTS module to get configuration for
    @return: plugin class-specific configuration
    """
    from ovos_plugin_manager.utils.config import get_plugin_config
    return get_plugin_config(config, 'tts', module)


def get_voice_id(plugin_name: str, lang: str, tts_config: dict) -> str:
    """Return ``<plugin_name>_<lang>_<hash>``; the hash does not depend on the key order of `tts_config`."""
    tts_hash = md5(json.dumps(tts_config,
                              sort_keys=True).encode("utf-8")).hexdigest()
    return f"{plugin_name}_{lang}_{tts_hash}"


def scan_voices() -> dict:
    """Write each voice of the installed TTS plugins to ``<xdg data>/OPM/voice_configs/<lang>/<voice_id>.json``.

    The keys priority, display_name, offline and gender move into a ``meta`` dict, and ``module`` is set to the plugin name.

    Returns:
        dict: voice_id to the voice configuration written
    """
    voice_ids = {}
    for lang in get_tts_supported_langs():
        VOICES_FOLDER = f"{xdg_data_home()}/OPM/voice_configs/{lang}"
        os.makedirs(VOICES_FOLDER, exist_ok=True)
        for plug, voices in get_tts_lang_configs(lang,
                                                 include_dialects=True).items():
            for voice in voices:
                voiceid = get_voice_id(plug, lang, voice)
                if "meta" not in voice:
                    voice["meta"] = {}
                noise = ["priority", "display_name", "offline", "gender"]
                for k in noise:
                    if k in voice:
                        voice["meta"][k] = voice.pop(k)
                voice["module"] = plug
                with open(f"{VOICES_FOLDER}/{voiceid}.json", "w") as f:
                    json.dump(voice, f, indent=4, ensure_ascii=False)
                voice_ids[voiceid] = voice
    return voice_ids


def get_voices(scan: bool = False) -> dict:
    """Read the voice configurations that `scan_voices` wrote; `scan=True` runs it first.

    Returns:
        dict: file name to voice configuration
    """
    if scan:
        scan_voices()
    voice_ids = {}
    for lang in get_tts_supported_langs():
        VOICES_FOLDER = f"{xdg_data_home()}/OPM/voice_configs/{lang}"
        if not os.path.isdir(VOICES_FOLDER):
            continue
        for voice in os.listdir(VOICES_FOLDER):
            with open(f"{VOICES_FOLDER}/{voice}") as f:
                voice_ids[voice] = json.load(f)
    return voice_ids


class OVOSTTSFactory:
    """ replicates the base mycroft class, but uses only OPM enabled plugins"""

    @staticmethod
    def get_class(config=None):
        """Factory method to get a TTS engine class based on configuration.

        The configuration file ``mycroft.conf`` contains a ``tts`` section with
        the name of a TTS module to be read by this method.

        "tts": {
            "module": <engine_name>
        }
        """
        config = config or get_tts_config()
        tts_module = config.get("module") or "ovos-tts-plugin-dummy"
        return load_tts_plugin(tts_module)

    @staticmethod
    def create(config=None):
        """Factory method to create a TTS engine based on configuration.

        The configuration file ``mycroft.conf`` contains a ``tts`` section with
        the name of a TTS module to be read by this method.

        "tts": {
            "module": <engine_name>
        }
        """
        tts_config = get_tts_config(config)
        tts_module = tts_config.get('module')
        if not tts_module:
            raise ValueError("tts 'module' is not set in config")
        try:
            clazz = OVOSTTSFactory.get_class(tts_config)
            if clazz:
                LOG.info(f'Found plugin {tts_module}')
                tts = clazz(config=tts_config)
                tts._plugin_id = tts_module
                tts.validator.validate()
                LOG.info(f'Loaded plugin {tts_module}')
            else:
                raise RuntimeError(f"unknown plugin: {tts_module}")
        except Exception:
            plugins = find_tts_plugins()
            modules = ",".join(plugins.keys())
            LOG.exception(f'The TTS plugin "{tts_module}" could not be loaded.'
                          f'\nAvailable modules: {modules}')
            raise
        return tts
