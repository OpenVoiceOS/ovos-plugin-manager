import enum
import functools
import threading
from time import monotonic
from abc import ABCMeta, abstractmethod
from typing import Callable, Optional

from ovos_utils.fakebus import FakeBus
from ovos_utils.log import LOG


class PlaybackEvent(enum.Enum):
    """Physical playback events a MediaBackend plugin can observe.

    These describe what actually happened inside the player process:
    a track started, playback paused/resumed/stopped, the media ended,
    or the player errored out. There is no "loaded" event here - loading
    is reported through ``load_track``'s return value, and turning that
    into a state transition (and any wire message) is the daemon's job,
    not the plugin's.

    ``PAUSED`` and ``RESUMED`` are **observation-only** and optional. Only
    an external observer (status listener, poller, engine callback) reports
    them. It reports each transition that it sees, also one that a verb of
    this plugin caused. On a backend with no observer they are never
    reported, and that is correct. A daemon therefore MUST NOT treat the
    arrival of ``PAUSED`` as the signal that a pause happened, and MUST NOT
    wait for one after calling ``pause()``. A report for a state that the
    daemon already holds is normal.
    """
    TRACK_START = "track_start"
    PAUSED = "paused"
    RESUMED = "resumed"
    STOPPED = "stopped"
    END_OF_MEDIA = "end_of_media"
    ERROR = "error"
    """Reported as ``report(PlaybackEvent.ERROR, error=str(exc))`` - the
    ``error`` kwarg is the normative payload key and its value is always a
    string description of what went wrong."""


def _opens_play(name, verb):
    """Wrap ``load_track`` or ``play``: ``load_track`` opens a new play, and
    ``play`` opens one when ``stop()`` ended the play before."""
    @functools.wraps(verb)
    def opener(self, *args, **kwargs):
        # A verb that a subclass reaches through super() is part of the
        # play that the subclass opened. The lock makes this call wait for
        # _stop_late_start, so the late stop of the play before does not
        # land on this one. It is not held while the verb runs, unless the
        # host calls the verb from an event that the late stop reports.
        if getattr(type(self), name) is opener:
            with self._play_lock:
                if name == "load_track" \
                        or self._play_id in (self._stopped_play,
                                             self._ended_play):
                    self._play_id += 1
        return verb(self, *args, **kwargs)
    opener.opens_play = True
    return opener


class MediaBackend(metaclass=ABCMeta):
    """Base class for all OCP media backend implementations.

    Media backends are single-track, playlists are handled by OCP.

    ``self.bus`` is a plugin-private transport, not a state channel. Use it
    for whatever ecosystem integration or plugin-private protocol the
    backend needs - e.g. a discovery announcement like
    ovos-media-plugin-mass's ``ovos.mass.ping`` - never to report playback
    state. Playback state flows exclusively through ``report``/
    ``bind_event_reporter``: the physical events the plugin observes
    (track started, paused, resumed, stopped, ended, errored). The daemon
    that owns the plugin is the only thing that translates those physical
    events into bus messages and drives the player state machine -
    including the LOADED_MEDIA transition, which is bookkeeping on
    ``load_track``'s return value and therefore not a ``PlaybackEvent``. A
    backend that emits any ``ovos.common_play.*`` state message itself is
    buggy by definition - the daemon owns that wire.

    Subprocess-shaped backends (anything wrapping an external player
    binary): a player process exiting with a nonzero return code is an
    ``ERROR``, never an ``END_OF_MEDIA``. Check the return code in the
    exit callback before calling ``report_track_end`` - a subprocess that
    dies because the file doesn't exist and one that finishes playing
    cleanly both look like "the process exited" to a naive callback, and
    only the return code tells them apart.

    Remote/side-channel backends (Cast, MPRIS, network players): the verb
    methods (``play``/``pause``/``resume``/``stop``) SHOULD be pure asks
    with zero ``report()`` calls of their own - asking a remote player to
    pause does not mean it *will* pause. The status listener or poller
    that watches the remote player's actual state is the sole reporter of
    what happened, so a change made outside OVOS entirely (a user pausing
    from the device's own app) still surfaces correctly as a
    ``PAUSED``/``RESUMED``/``STOPPED`` report.

    Say it as one rule: a backend with an external observer SHOULD have
    exactly one reporting path, and it is the observer. A backend without
    one reports from its verbs. Two ports of this template solved the same
    problem in opposite ways - one tracked its self-caused transitions so
    its poller would not re-report them, the other made its verbs silent
    and let its listener report everything - and both were defensible
    because the template did not say which. The observer-only shape is the
    rule here, because one path cannot disagree with itself, while two
    paths must be kept in agreement forever.

    External-state detection may be event-driven (native signals or
    listener callbacks from the remote player's own SDK - preferred where
    available) or polled state-diffing (acceptable when no event exists:
    compare the freshly-polled state against the last seen state and
    report only the transition, not the polled state itself).

    Arguments:
        config (dict): configuration dict for the instance
        bus (MessageBusClient): plugin-private messagebus connection, for
            non-state ecosystem integration only. Defaults to a FakeBus
            when not provided, so a backend is always safe to construct
            and drive standalone (e.g. in tests) without a real bus.
    """

    can_seek: bool = False
    can_pause: bool = True
    is_remote: bool = False

    # Seconds after stop() in which a TRACK_START is the late start of
    # the stopped play: longer than the request timeout of a remote player
    # (10 seconds in pychromecast 14).
    _LATE_START_WINDOW = 30.0

    # A play is what one load_track() call asks for, or a play() call
    # after stop() or after the play ended. _play_id counts them. _started_play is the play of
    # the last TRACK_START, _stopped_play is the play that stop() ended,
    # and _late_play is the play whose late start the helper stops.
    # _halted_play is the play that a stop holds: _stop() took, or the
    # helper stopped its late start, and no start was forwarded since.
    # Play 0 is the state before the first play: it counts as started
    # and stopped, so nothing is in flight.
    # Class defaults, because a legacy AudioBackend class that shares a
    # backend base class does not call MediaBackend.__init__. Each write
    # goes to the instance.
    _play_id = 0
    _started_play = 0
    _stopped_play = 0
    _ended_play = 0
    _stop_deadline = 0.0
    _late_play = None
    _halted_play = None
    _late_stop: Optional[threading.Thread] = None
    _shut_down = False

    def __init__(self, config=None, bus=None):
        self.supports_mime_hints = False
        self.config = config or {}
        self.bus = bus or FakeBus()
        self.meta = {}
        self._event_reporter: Optional[Callable[..., None]] = None
        self._stop_requested = False

    @property
    def _play_lock(self) -> threading.RLock:
        """The lock of this backend, made on first use: ``setdefault`` on
        the instance dict is atomic, so two threads get the same lock.
        Reentrant, because a host can open a play from an event that
        ``_stop`` reports on the helper thread."""
        return self.__dict__.setdefault("_play_lock", threading.RLock())

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        # getattr, not cls.__dict__: a mixin can supply the verb. The
        # abstract verb of MediaBackend stays as it is: a wrapped copy on
        # this class would hide the verb of a base class that comes later
        # in the MRO.
        for verb in ("load_track", "play"):
            method = getattr(cls, verb)
            if method is not getattr(MediaBackend, verb) \
                    and not hasattr(method, "opens_play"):
                setattr(cls, verb, _opens_play(verb, method))

    def bind_event_reporter(self, reporter: Callable[..., None]) -> None:
        """Register the callable the daemon uses to receive playback events.

        The normative call signature is ``reporter(event, **data)``: the
        reporter is always called positionally with a ``PlaybackEvent`` as
        the first argument, followed by event-specific data as keyword
        arguments (e.g. ``error=str(exc)`` for ``PlaybackEvent.ERROR``).
        A reporter may declare ``**kwargs`` to accept any event, or name
        only the specific keywords it cares about.

        Arguments:
            reporter: callable invoked as ``reporter(event, **data)`` every
                time the plugin observes a physical playback event.
        """
        self._event_reporter = reporter

    def report(self, event: PlaybackEvent, **data) -> None:
        """Report a physical playback event to the daemon, if bound.

        Always calls the bound reporter as ``reporter(event, **data)`` -
        see ``bind_event_reporter`` for the normative signature. No-ops
        (with a debug log) when no reporter has been registered, so
        backends can be constructed and exercised standalone, e.g. in
        tests, without a daemon attached.

        Plugins MUST attach the ``uri`` of the track the event belongs
        to when reporting ``PlaybackEvent.END_OF_MEDIA`` and
        ``PlaybackEvent.ERROR`` - ``self.report(PlaybackEvent.END_OF_MEDIA,
        uri=<the uri load_track received>)`` - so the daemon can detect and
        drop a stale event that outlives its track (e.g. a late callback
        from a previous track's watcher thread firing after a new track
        has already loaded). An event without a ``uri`` cannot be
        staleness-checked, so ``report`` logs an error and drops it.

        The first ``TRACK_START`` after a ``stop()`` that came before the
        start is not forwarded - see ``stop``.

        **Re-entrancy.** A plugin MAY call ``report()`` synchronously from
        inside any verb, including ``stop()``: a backend that stops its
        player and observes the stop in the same call stack is ordinary
        and correct. The reporter therefore runs on the caller's own
        thread, and the daemon re-enters its own event handling before the
        verb has returned. A host MUST NOT hold a lock across a verb call.
        Snapshot what it needs under a brief lock, release it, and only
        then call the backend. ovos-media wedged permanently on exactly
        this: it called ``stop()`` under its non-reentrant lock, the
        backend reported from inside ``stop()``, and the handler wanted
        the same lock. A plugin MUST NOT hold a lock of its own across
        ``report()`` or ``report_track_end()``: the host can call a verb
        from the reporter, and a verb can wait for a stop that needs the
        plugin's lock.

        **Reporter faults.** An exception of the bound reporter is logged
        and not raised: the reporter is code of the host, and a fault of
        the host must not end a thread of the player or stop a verb half
        way.
        """
        if event in (PlaybackEvent.END_OF_MEDIA, PlaybackEvent.ERROR):
            self._ended_play = self._play_id
        if event == PlaybackEvent.TRACK_START:
            # One read: the host can open the next play while this runs.
            play = self._play_id
            if self._stopped_play == play and self._started_play != play \
                    and monotonic() < self._stop_deadline:
                # The player confirms a start that stop() already ended.
                # The player may have had nothing to stop at that time, so
                # the stop is applied again, and the end of this play is a
                # STOPPED. Not on this thread: it can be the thread that
                # delivers the player's answer to the stop command.
                LOG.debug(f"{self.__class__.__name__} reported TRACK_START "
                          f"after stop(), stopping again")
                if self._late_play != play:
                    self._late_play = play
                    self._late_stop = threading.Thread(
                        target=self._stop_late_start, args=(play,),
                        daemon=True, name="MediaBackend-late-stop")
                    self._late_stop.start()
                return
            self._started_play = play
            self._late_play = None
            # A new track is playing, so any stop recorded against the
            # previous one is spent. The flag must never cross a track
            # boundary: a stop() whose track ended without reaching
            # report_track_end would otherwise make the NEXT track's
            # natural end report STOPPED.
            #
            # This is before the unbound early return on purpose. The flag
            # is internal state that governs later reports, not a report,
            # so a backend with no reporter bound must still clear it.
            self._stop_requested = False
            self._halted_play = None
        if self._event_reporter is None:
            LOG.debug(f"{self.__class__.__name__} not bound to an event "
                      f"reporter, dropping {event}")
            return
        if event in (PlaybackEvent.END_OF_MEDIA, PlaybackEvent.ERROR) \
                and not data.get("uri"):
            LOG.error(f"{self.__class__.__name__} reported {event} without "
                      f"a uri, dropping it (uri is required)")
            return
        try:
            self._event_reporter(event, **data)
        except Exception:
            # the caller is a thread of the player, or a verb half done
            LOG.exception(f"{self.__class__.__name__}: the event reporter "
                          f"raised on {event}")

    def _stop_late_start(self, play_id: int) -> None:
        """Stop a play that started after ``stop()`` ended it, unless the
        host opened the next play or shut the backend down. The stop is
        then spent: the play counts as started.

        The next ``load_track()`` or ``play()`` call of the host waits
        until ``_stop`` returns. With a remote player that answers no
        command, that is the timeout of its stop command (10 seconds in
        pychromecast 14)."""
        with self._play_lock:
            if self._shut_down or play_id != self._play_id \
                    or self._started_play == play_id:
                return
            self._stop_requested = True
            self._halted_play = play_id
            try:
                self._stop()
            except Exception:
                LOG.exception(f"{self.__class__.__name__} failed to stop a "
                              f"track that started after stop()")
            finally:
                # _stop() can report an event from which the host opens the
                # next play on this thread.
                if self._play_id == play_id:
                    self._started_play = play_id

    def report_track_end(self, uri: str = None, error=None) -> None:
        """Report that a track ended, from a callback that cannot itself
        tell a requested stop from a natural end.

        This is THE way to report the end of a track from an exit/status
        callback that only sees "playback is no longer happening" -
        e.g. a subprocess exit handler, or an MPRIS ``Stopped`` transition
        - and has no other way to know whether OVOS asked for the stop or
        the track simply finished on its own.

        Dispatches based on why playback ended:

        - ``error`` is not None: reports ``PlaybackEvent.ERROR`` with
          ``error=str(error)``. A nonzero subprocess exit code or an
          engine-reported failure MUST be passed here - it must never be
          mapped to a natural end just because the process/session exited.
        - ``error`` is None and ``stop()`` was called since the last
          report, or ``stop()`` ended the current play: reports
          ``PlaybackEvent.STOPPED``. A player can end two tracks for one
          ``stop()``, when the stop comes during a switch.
        - otherwise: reports ``PlaybackEvent.END_OF_MEDIA``.

        Always clears the pending explicit-stop flag afterward, whichever
        branch was taken, so the next end-of-track callback starts clean.

        Arguments:
            uri: the uri of the track this end-of-playback event belongs
                to, forwarded to ``report`` for daemon-side staleness
                checks (see ``report``). Required for ``END_OF_MEDIA`` and
                ``ERROR``: without it ``report`` drops the event.
            error: the exception or error description if playback ended
                because of a failure, else None.
        """
        try:
            if error is not None:
                self.report(PlaybackEvent.ERROR, error=str(error), uri=uri)
            elif self._stop_requested \
                    or self._halted_play == self._play_id:
                self.report(PlaybackEvent.STOPPED, uri=uri)
            else:
                self.report(PlaybackEvent.END_OF_MEDIA, uri=uri)
        finally:
            self._stop_requested = False

    @abstractmethod
    def supported_uris(self):
        """List of supported uri types.

        Returns:
            list: Supported uri's
        """

    @abstractmethod
    def load_track(self, uri: str, metadata: dict = None) -> bool:
        """Load a track for playback.

        Signals success/failure of loading. The daemon owns the
        LOADED_MEDIA state transition on a True return.

        Arguments:
            uri (str): uri to load
            metadata (dict): track metadata

        On an engine with no separate prepare step, loading and starting
        are one operation, and ``load_track`` MAY begin physical playback.
        mplayer's slave-mode ``loadfile`` is the example. Such a backend
        reports ``TRACK_START`` from ``load_track``, and its ``play()`` is
        allowed to be close to a no-op. A daemon MUST therefore tolerate a
        ``TRACK_START`` that arrives before it calls ``play()``, and MUST
        NOT treat that ordering as an error.

        Returns:
            bool: True if the track was loaded successfully
        """

    @abstractmethod
    def play(self):
        """Start playback.

        Starts playing the loaded track. On a backend whose engine has no
        separate prepare step this may be close to a no-op, because
        ``load_track`` already started the audio - see ``load_track``.
        """

    def stop(self) -> bool:
        """Stop playback.

        Concrete template method: records that a stop was explicitly
        requested (so a subsequent ``report_track_end`` from an exit/
        status callback can tell this apart from a natural end), then
        delegates to ``_stop`` for the actual work. Plugins implement
        ``_stop``, not ``stop``.

        **A stop before the start.** ``stop()`` ends the current play, also
        when the player has not confirmed its start. For such a play, the
        first ``TRACK_START`` that arrives before the next ``load_track()``
        or ``play()`` call and within 30 seconds is not forwarded:
        ``_stop`` is called again on a helper thread, and the end of that
        play reports ``STOPPED``. A backend keeps no state for this window
        and reports what its player does.

        Returns:
            bool: True if playback was stopped, otherwise False
        """
        # One read: another thread can open the next play while this runs.
        play = self._play_id
        self._stopped_play = play
        self._stop_deadline = monotonic() + self._LATE_START_WINDOW
        self._stop_requested = True
        self._halted_play = play
        stopped = False
        try:
            stopped = self._stop()
        finally:
            if not stopped and self._late_play != play:
                # The stop did not take (False, or it raised), and the
                # helper stopped no late start meanwhile. Leaving the flag
                # set would make this track's next natural end report
                # STOPPED, and by this template's own design the daemon
                # must not second-guess a reported fact: the playlist
                # would stop advancing with nothing in the log to say why.
                self._stop_requested = False
                self._halted_play = None
        return stopped

    @abstractmethod
    def _stop(self) -> bool:
        """Perform the actual stop.

        Called by ``stop()`` after it has recorded the explicit-stop flag.
        Implement this, not ``stop``, in backends.

        The template calls it a second time, from a helper thread, when the
        player confirms a start after ``stop()``. It MUST therefore be safe
        from a thread that is not the host's, and when nothing plays.

        Returns:
            bool: True if playback was stopped, otherwise False
        """

    @abstractmethod
    def pause(self):
        """Pause playback.

        Stops playback but may be resumed at the exact position the pause
        occurred.
        """

    @abstractmethod
    def resume(self):
        """Resume paused playback.

        Resumes playback after being paused.
        """

    def lower_volume(self):
        """Lower volume.

        Used to implement audio ducking. Called when OpenVoiceOS is
        listening or speaking to make sure the media playing isn't
        interfering. No-op by default.
        """

    def restore_volume(self):
        """Restore normal volume.

        Called to restore the playback volume to its previous level after
        OpenVoiceOS has lowered it using ``lower_volume``. No-op by default.
        """

    def get_track_length(self) -> Optional[int]:
        """
        Get the duration of the current track in milliseconds.

        Two different unknowns, and they are not the same answer:

        * ``None`` -- nothing is playing, so there is no track to have a
          duration.
        * ``-1`` -- something is playing but it has no finite duration. A
          live stream is the case: it has a position but no end.
        * otherwise the duration in milliseconds.

        Concrete default returns ``None``, since ``can_seek`` defaults to
        False and a backend that can't seek has no reason to track
        duration. Backends that support seeking should override this,
        return a real value, and set ``can_seek = True``.
        """
        return None

    def get_track_position(self) -> Optional[int]:
        """
        Get current playback position in milliseconds.

        * ``None`` -- nothing is playing, so there is no position.
        * otherwise the elapsed position in milliseconds. A live stream
          answers here like any other track: it has no known length, but it
          does have an elapsed position.

        Concrete default returns ``None``; see ``get_track_length``.
        Backends that support seeking should override this and set
        ``can_seek = True``.

        ``0`` is a legitimate position -- the start of a track -- and is not
        an unknown. A consumer must therefore test ``is None`` rather than
        coalesce with ``or``, which cannot tell ``0`` from ``None`` and
        would treat the first millisecond of every track as unknown.

        A consumer that computes a RELATIVE seek skips it when the position
        is ``None``: there is no base to offset from, and guessing one seeks
        somewhere the listener did not ask for. That is what the in-fleet
        consumers do rather than a rule this template has to invent --
        ``AudioBackend.seek_forward``/``seek_backward`` in the v1 template
        return early on ``None``, and the media daemon's relative-seek
        handler does the same before it offsets.
        """
        return None

    def set_track_position(self, milliseconds: int):
        """
        Seek to a position in milliseconds.

        Concrete default is a no-op (with a debug log); it is only
        meaningful when ``can_seek`` is True. Backends that support
        seeking should override this, perform the seek, and set
        ``can_seek = True``.

          Args:
                milliseconds (int): number of milliseconds of final position
        """
        LOG.debug(f"{self.__class__.__name__} does not support seeking "
                  f"(can_seek=False), ignoring set_track_position({milliseconds})")

    def track_info(self):
        """Get info about current playing track.

        Returns:
            dict: Track info containing atleast the keys artist and album.
        """
        return self.meta

    def shutdown(self):
        """Perform clean shutdown.

        Implements any media backend specific shutdown procedures.
        """
        self._shut_down = True
        self.stop()


class AudioPlayerBackend(MediaBackend):
    """ for audio"""


class RemoteAudioPlayerBackend(AudioPlayerBackend):
    """Base class for remote audio backends.

    RemoteAudioBackends will always be checked after the normal
    AudioBackends to make playback start locally by default.

    An example of a RemoteAudioBackend would be things like mopidy servers, etc.
    """
    is_remote = True


class VideoPlayerBackend(MediaBackend):
    """ for video"""


class RemoteVideoPlayerBackend(VideoPlayerBackend):
    """Base class for remote video backends.

    RemoteVideoBackends will always be checked after the normal
    VideoBackends to make playback start locally by default.

    An example of a RemoteVideoBackend would be things like Chromecasts, etc.
    """
    is_remote = True


class WebPlayerBackend(MediaBackend):
    """ for web pages"""


class RemoteWebPlayerBackend(WebPlayerBackend):
    """Base class for remote web backends.

    RemoteWebBackends will always be checked after the normal
    WebBackends to make playback start locally by default.

    An example of a RemoteWebBackend would be
    things that can render a webpage in a different machine
    """
    is_remote = True
