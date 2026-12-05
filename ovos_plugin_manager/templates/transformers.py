import abc
from typing import Dict, FrozenSet, List, Tuple, Optional

from ovos_bus_client.util import get_mycroft_bus
from ovos_config.config import Configuration
from ovos_config.locale import get_default_lang
from ovos_plugin_manager.templates.pipeline import IntentHandlerMatch
from ovos_utils.log import LOG

from ovos_plugin_manager.utils import ReadWriteStream


class MetadataTransformer:
    """ runs after utterance transformers and before intent service"""

    def __init__(self, name, priority=50, config=None):
        self.name = name
        self.bus = None
        self.priority = priority
        if not config:
            config_core = dict(Configuration())
            config = config_core.get("metadata_transformers", {}).get(self.name)
        self.config = config or {}

    def bind(self, bus=None):
        """ attach messagebus """
        self.bus = bus or get_mycroft_bus()

    def initialize(self):
        """ perform any initialization actions """
        pass

    def transform(self, context: dict = None) -> dict:
        """
        Optionally transform passed context
        eg. inject default values or convert metadata format
        :param context: existing Message context from all previous transformers
        :returns: dict of possibly modified or additional context
        """
        context = context or {}
        return context

    def default_shutdown(self):
        """ perform any shutdown actions """
        pass


class UtteranceTransformer:
    """ runs before metadata transformers and intent service"""

    def __init__(self, name, priority=50, config=None):
        self.name = name
        self.bus = None
        self.priority = priority
        if not config:
            config_core = dict(Configuration())
            config = config_core.get("utterance_transformers", {}).get(self.name)
        self.config = config or {}

    def bind(self, bus=None):
        """ attach messagebus """
        self.bus = bus or get_mycroft_bus()

    def initialize(self):
        """ perform any initialization actions """
        pass

    def transform(self, utterances: List[str],
                  context: dict = None) -> Tuple[List[str], dict]:
        """
        Optionally transform passed utterances and/or return additional context
        :param utterances: List of str utterances to parse
        :param context: existing Message context associated with utterances
        :returns: tuple of (possibly modified utterances, additional context)
        """
        return utterances, {}

    def default_shutdown(self):
        """
        Performs any necessary shutdown or cleanup actions.
        
        Intended to be overridden by subclasses to implement custom shutdown logic.
        """
        pass


class IntentTransformer:
    """ runs before selected intent is triggered, can be used to inject message.data"""

    def __init__(self, name, priority=50, config=None):
        """
        Initializes the IntentTransformer with a name, priority, and optional configuration.
        
        If no configuration is provided, attempts to load it from the global configuration under "intent_transformers" using the given name.
        """
        self.name = name
        self.bus = None
        self.priority = priority
        if not config:
            config_core = dict(Configuration())
            config = config_core.get("intent_transformers", {}).get(self.name)
        self.config = config or {}

    def bind(self, bus=None):
        """
        Attach a message bus instance to the transformer.
        
        If no bus is provided, the default Mycroft message bus is used.
        """
        self.bus = bus or get_mycroft_bus()

    def initialize(self):
        """
        Performs any necessary initialization actions for the transformer.
        
        Intended to be overridden by subclasses to implement custom setup logic.
        """
        pass

    @abc.abstractmethod
    def transform(self, intent: IntentHandlerMatch) -> IntentHandlerMatch:
        """
        Transforms the intent match object before the intent handler is triggered.
        
        This method can be used to modify or inject data into the intent, such as performing named entity recognition (NER) or altering match data. By default, it returns the intent unchanged.
        
        Use `intent.lang` as the language of the utterance. Do not read the session for it. A returned match with no `lang` keeps the `lang` of the match that the transformer received.

        Args:
            intent: The intent match object to be transformed.
        
        Returns:
            The transformed intent match object.
        """
        return intent

    def default_shutdown(self):
        """
        Performs any necessary shutdown actions for the transformer.
        
        Intended to be overridden by subclasses to implement cleanup procedures.
        """
        pass



class TypedSlotsTransformer:
    """Computes the typed-slots map (OVOS-INTENT-1 §5.6) after the utterance
    and metadata transformer chains and before the first matcher runs
    (OVOS-TRANSFORM-1 §3.7).

    Ownership split: the plugin computes and returns the map for the
    declared types it is given; the orchestrator selects a single loaded
    plugin, hands it the declared types, drops any key naming an
    unregistered type, replaces whatever map a producer already placed on
    the Message, discards the map outright when a later utterance rewrite
    invalidates its spans, and carries the surviving map to dispatch. This
    transformer MUST NOT touch ``utterances`` or ``Message.context`` for
    this purpose - that is an utterance or metadata transformer's job.
    """

    #: Types this plugin is able to compute, as self-description for a
    #: deployment choosing between plugins. The orchestrator does not read it
    #: and never withholds the call from a plugin whose declared types look
    #: irrelevant: OVOS-TRANSFORM-1 §3.7 lets a transformer compute every
    #: registered type where the deployment asks for that, so skipping it on
    #: the strength of its declaration would discard values it may produce.
    supported_types: FrozenSet[str] = frozenset()

    def __init__(self, name, priority=50, config=None):
        self.name = name
        self.bus = None
        self.priority = priority
        if not config:
            config_core = dict(Configuration())
            config = config_core.get("typed_slots_transformers", {}).get(self.name)
        self.config = config or {}

    def bind(self, bus=None):
        """ attach messagebus """
        self.bus = bus or get_mycroft_bus()

    def initialize(self):
        """ perform any initialization actions """
        pass

    def transform(self, utterances: List[str], declared_types: FrozenSet[str],
                  session) -> Dict[str, List[dict]]:
        """
        Compute the typed-slots map for the given candidate utterances.

        :param utterances: candidate utterance list as the preceding
            transformer chains left it
        :param declared_types: set of types declared by registered intents
        :param session: the active Session, e.g. for ``location.tz`` when
            resolving a ``date``
        :returns: dict mapping type name to a list of
            ``{"span": [start, end], "surface": str, "value": ...}`` entries
        """
        return {}

    def default_shutdown(self):
        """ perform any shutdown actions """
        pass


class AudioTransformer:
    """process audio data and optionally transform it before STT stage"""

    def __init__(self, name, priority=50, config=None):
        self.name = name
        self.bus = None
        self.priority = priority
        self.config = config or self._read_mycroft_conf()

        # listener config
        self.sample_width = self.config.get("sample_width", 2)
        self.channels = self.config.get("channels", 1)
        self.sample_rate = self.config.get("sample_rate", 16000)

        # buffers with audio chunks to be used in predictions
        # always cleared before STT stage
        # 16000 samples/second * 2 bytes/sample * 3 seconds = 96000 bytes.
        self.noise_feed = ReadWriteStream(max_size=96000)  # 3 second buffer
        self.hotword_feed = ReadWriteStream(max_size=96000)  # 3 seconds buffer
        # 16000 samples/second * 2 bytes/sample * 10 seconds = 320000 bytes.
        self.speech_feed = ReadWriteStream(max_size=320000)  # 10 seconds buffer

    def _read_mycroft_conf(self):
        config_core = dict(Configuration())
        config = config_core.get("audio_transformers", {}).get(self.name) or {}
        listener_config = config_core.get("listener") or {}
        for k in ["sample_width", "sample_rate", "channels"]:
            if k not in config and k in listener_config:
                config[k] = listener_config[k]
        return config

    def bind(self, bus=None):
        """
        Attach a message bus to this transformer, defaulting to the global Mycroft bus when omitted.
        
        Parameters:
            bus (optional): Message bus client to attach. If not provided, the global Mycroft bus returned by `get_mycroft_bus()` is used.
        """
        self.bus = bus or get_mycroft_bus()

    def feed_audio_chunk(self, chunk: bytes) -> None:
        """Feed a non-speech audio chunk; appends the (possibly modified) chunk to :attr:`noise_feed`."""
        chunk = self.on_audio(chunk)
        self.noise_feed.write(chunk)

    def feed_hotword_chunk(self, chunk: bytes) -> None:
        """
        Append a hotword audio chunk to the transformer's hotword buffer after processing.
        
        The chunk is passed to `on_hotword` for optional transformation and then written to
        the `hotword_feed` buffer for later use.
        """
        chunk = self.on_hotword(chunk)
        self.hotword_feed.write(chunk)

    def feed_speech_chunk(self, chunk: bytes) -> None:
        """
        Feed a speech audio chunk recorded after hotword detection into the speech buffer.
        
        Parameters:
            chunk (bytes): Raw audio bytes captured after hotword detection; will be processed by `on_speech` and appended to the transformer's `speech_feed` buffer.
        """
        chunk = self.on_speech(chunk)
        self.speech_feed.write(chunk)

    def feed_speech_utterance(self, chunk: bytes) -> bytes:
        """
        Process a complete speech utterance and return the (possibly modified) audio.
        
        Parameters:
        	chunk (bytes): Raw audio bytes of the complete speech utterance.
        
        Returns:
        	audio (bytes): The processed audio bytes (modified or original).
        """
        return self.on_speech_end(chunk)

    def reset(self) -> None:
        """Clear all audio buffers. Called at the end of each prediction cycle."""
        self.speech_feed.clear()
        self.hotword_feed.clear()
        self.noise_feed.clear()

    def initialize(self):
        """ perform any initialization actions """
        pass

    def on_audio(self, audio_data):
        """ Take any action you want, audio_data is a non-speech chunk
        """
        return audio_data

    def on_hotword(self, audio_data):
        """ Take any action you want, audio_data is a full wake/hotword
        Common action would be to prepare to received speech chunks
        NOTE: this might be a hotword or a wakeword, listening is not assured
        """
        return audio_data

    def on_speech(self, audio_data):
        """ Take any action you want, audio_data is a speech chunk (NOT a
        full utterance) during recording
        """
        return audio_data

    def on_speech_end(self, audio_data):
        """ Take any action you want, audio_data is the full speech audio
        """
        return audio_data

    def transform(self, audio_data):
        """ return any additional message context to be passed in
        recognize_loop:utterance message, usually a streaming prediction
        Optionally make the prediction here with saved chunks from other handlers
        """
        return audio_data, {}

    def default_shutdown(self):
        """ perform any shutdown actions """
        pass


class DialogTransformer:
    """ runs before TTS stage"""

    def __init__(self, name, priority=50, config=None):
        self.name = name
        self.bus = None
        self.priority = priority
        if not config:
            config_core = dict(Configuration())
            config = config_core.get("dialog_transformers", {}).get(self.name)
        self.config = config or {}

    def bind(self, bus=None):
        """ attach messagebus """
        self.bus = bus or get_mycroft_bus()

    def initialize(self):
        """ perform any initialization actions """
        pass

    def transform(self, dialog: str, context: dict = None) -> Tuple[str, dict]:
        """
        Optionally transform passed dialog and/or return additional context
        :param dialog: str utterance to mutate before TTS
        :returns: str mutated dialog
        """
        return dialog, context

    def default_shutdown(self):
        """ perform any shutdown actions """
        pass


class TTSTransformer:
    """ runs after TTS stage but before playback"""

    def __init__(self, name, priority=50, config=None):
        self.name = name
        self.bus = None
        self.priority = priority
        if not config:
            config_core = dict(Configuration())
            config = config_core.get("tts_transformers", {}).get(self.name)
        self.config = config or {}

    def bind(self, bus=None):
        """ attach messagebus """
        self.bus = bus or get_mycroft_bus()

    def initialize(self):
        """ perform any initialization actions """
        pass

    def transform(self, wav_file: str, context: dict = None) -> Tuple[str, dict]:
        """
        Optionally transform passed wav_file and return path to transformed file
        :param wav_file: path to wav file generated in TTS stage
        :returns: path to transformed wav file for playback
        """
        return wav_file, context

    def default_shutdown(self):
        """ perform any shutdown actions """
        pass


class AudioLanguageDetector(AudioTransformer):

    @property
    def valid_langs(self) -> List[str]:
        return list(
            set([get_default_lang()] + Configuration().get("secondary_langs", []))
        )

    @abc.abstractmethod
    def detect(self, audio_data: bytes, valid_langs: Optional[List] = None) -> Tuple[str, float]:
        raise NotImplementedError

    # plugin api
    def transform(self, audio_data: bytes):
        lang, prob = self.detect(audio_data)
        LOG.info(f"Detected speech language '{lang}' with probability {prob}")
        return audio_data, {"stt_lang": lang, "lang_probability": prob}
