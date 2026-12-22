from abc import ABCMeta, abstractmethod
from queue import Queue
from threading import Thread, Event
from typing import List, Tuple, Optional, Set, Union

from ovos_bus_client.session import SessionManager
from ovos_plugin_manager.templates.transformers import AudioLanguageDetector
from ovos_plugin_manager.utils.config import get_plugin_config
from ovos_utils import classproperty
from ovos_spec_tools import standardize_lang
from ovos_utils.log import LOG
from ovos_utils.process_utils import RuntimeRequirements
from ovos_plugin_manager.utils.audio import AudioData
from ovos_config import Configuration


class STT(metaclass=ABCMeta):
    """ STT Base class, all  STT backends derives from this one. """

    def __init__(self, config=None):
        self.config_core = Configuration()
        self._lang = None
        self._credential = None
        self._keys = None

        self.config = config or {}

        self.can_stream = False
        self._recognizer = None
        self._detector = None

    def bind(self, detector: AudioLanguageDetector):
        self._detector = detector
        LOG.debug(f"{self.__class__.__name__} - Assigned lang detector: {detector}")

    def detect_language(self, audio, valid_langs: Optional[Union[Set[str], List[str]]] = None) -> Tuple[str, float]:
        if self._detector is None:
            raise NotImplementedError(f"{self.__class__.__name__} does not support audio language detection")
        return self._detector.detect(audio, valid_langs=valid_langs or self.available_languages)

    @classproperty
    def runtime_requirements(cls):
        """Connectivity that the plugin needs before it loads; plugins override it."""
        return RuntimeRequirements()

    @property
    def lang(self):
        return standardize_lang(self._lang or \
                                    self.config.get("lang") or \
                                    SessionManager.get().lang)

    @lang.setter
    def lang(self, val):
        # backwards compat
        self._lang = standardize_lang(val)

    @abstractmethod
    def execute(self, audio: AudioData, language: Optional[str] = None) -> str:
        # TODO - eventually deprecate this and make transcribe the @abstractmethod
        """Return the best transcription of `audio`.

        `language` is a BCP-47 tag; the engine uses its own language when it is None.
        """
        pass

    def transcribe(self, audio: AudioData, lang: Optional[str] = None) -> List[Tuple[str, float]]:
        """Return a list of ``(transcription, confidence)`` for `audio`.

        ``lang="auto"`` runs language detection, and falls back to `self.lang` when it fails.
        """
        if lang == "auto":
            try:
                lang, prob = self.detect_language(audio, self.available_languages)
            except Exception as e:
                LOG.error(f"Language detection failed: {e}. Falling back to default language.")
                lang = self.lang  # Fall back to default language
        return [(self.execute(audio, lang), 1.0)]

    @classproperty
    @abstractmethod
    def available_languages(cls) -> Set[str]:
        """Languages that this engine supports; engines override it."""


class StreamThread(Thread, metaclass=ABCMeta):
    """Base class of the worker thread of a StreamingSTT."""

    def __init__(self, queue, language):
        super().__init__()
        self.language = standardize_lang(language)
        self.queue = queue
        self.text = None

    def _get_data(self):
        while True:
            d = self.queue.get()
            if d is None:
                break
            yield d
            self.queue.task_done()

    def run(self):
        return self.handle_audio_stream(self._get_data(), self.language)

    def finalize(self):
        """ return final transcription """
        return self.text

    @abstractmethod
    def handle_audio_stream(self, audio, language):
        pass


class StreamingSTT(STT, metaclass=ABCMeta):
    """Base class of threaded streaming STT engines."""

    def __init__(self, config=None):
        super().__init__(config)
        self.stream = None
        self.can_stream = True
        self.transcript_ready = Event()

    def stream_start(self, language=None):
        """Stop the active stream and start one in `language` (default `self.lang`)."""
        self.stream_stop()
        self.queue = Queue()
        self.stream = self.create_streaming_thread()
        self.stream.language = standardize_lang(language or self.lang)
        self.transcript_ready.clear()
        self.stream.start()

    def stream_data(self, data: bytes):
        """Queue a chunk of raw audio for the active stream."""
        self.queue.put(data)

    def stream_stop(self):
        """End the active stream; return its final transcription, or None when no stream is active."""
        if self.stream is not None:
            self.queue.put(None)
            self.stream.join()
            text = self.stream.finalize()
            self.stream = None
            self.queue = None
            self.transcript_ready.set()
            return text
        return None

    def execute(self, audio: Optional[AudioData] = None,
                language: Optional[str] = None) -> Optional[str]:
        """Same as `stream_stop`; `audio` and `language` are ignored."""
        return self.stream_stop()

    def transcribe(self, audio: Optional[AudioData] = None,
                   lang: Optional[str] = None) -> List[Tuple[Optional[str], float]]:
        """Return ``[(final transcription, 1.0)]`` of the active stream; the arguments are ignored."""
        return [(self.execute(audio, lang), 1.0)]

    @abstractmethod
    def create_streaming_thread(self):
        pass