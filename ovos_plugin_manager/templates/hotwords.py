import abc
from typing import Optional, Dict, Any

from ovos_config import Configuration
from ovos_utils import classproperty
from ovos_utils.process_utils import RuntimeRequirements


def msec_to_sec(msecs):
    """Convert milliseconds to seconds."""
    return msecs / 1000


class HotWordEngine:
    """Hotword/Wakeword base class to be implemented by all wake word plugins.

    Arguments:
        key_phrase (str): string representation of the wake word
        config (dict): Configuration block for the specific wake word
    """

    def __init__(self, key_phrase: str, config: Optional[Dict[str, Any]] = None):
        self.key_phrase = str(key_phrase).lower()
        self.config = config or Configuration().get("hotwords", {}).get(self.key_phrase, {})

    @classproperty
    def runtime_requirements(cls):
        """Connectivity that the plugin needs before it loads; the default is a fully offline plugin."""
        return RuntimeRequirements(internet_before_load=False,
                                   network_before_load=False,
                                   requires_internet=False,
                                   requires_network=False,
                                   no_internet_fallback=True,
                                   no_network_fallback=True)

    @abc.abstractmethod
    def found_wake_word(self) -> bool:
        """Return True if the wake word was detected.

        Implementations reset their detection state here.
        """
        raise NotImplementedError()

    def reset(self):
        """
        Reset the WW engine to prepare for a new detection
        """
        pass

    @abc.abstractmethod
    def update(self, chunk: bytes):
        """Process a chunk of audio data and update the detection state."""
        raise NotImplementedError()

    def stop(self):
        """Shut down the wake word engine, e.g. unload data or stop external processes."""

    def shutdown(self):
        """
        Compatibility wrapper for `self.stop`
        """
        self.stop()


class HotWordVerifier:
    """hotword verifier plugins double check predictions from wakeword detections.
    Their main job is to filter false activations
    """
    def __init__(self, config: Optional[Dict[str, Any]] = None):
        self.config = config or {}

    @abc.abstractmethod
    def verify(self, chunk: bytes) -> bool:
        """chunk is the audio from a wake word detection"""
        raise NotImplementedError()
