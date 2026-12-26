# Copyright 2024, OpenVoiceOS
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Unit tests for ovos_plugin_manager.templates.media (MediaBackend v2)."""

import ast
import inspect
import threading
import unittest
from unittest.mock import MagicMock, call, patch

from ovos_plugin_manager.templates.media import (
    AudioPlayerBackend,
    MediaBackend,
    PlaybackEvent,
    RemoteAudioPlayerBackend,
    RemoteVideoPlayerBackend,
    RemoteWebPlayerBackend,
    VideoPlayerBackend,
    WebPlayerBackend,
)


# ---------------------------------------------------------------------------
# Concrete subclass helper
# ---------------------------------------------------------------------------

class _ConcreteMediaBackend(MediaBackend):
    """Minimal concrete MediaBackend for testing."""

    def supported_uris(self):
        return ["file", "http"]

    def load_track(self, uri: str, metadata: dict = None) -> bool:
        self.meta.update(metadata or {})
        return True

    def play(self):
        self.report(PlaybackEvent.TRACK_START)

    def _stop(self) -> bool:
        self.report_track_end()
        return True

    def pause(self):
        self.report(PlaybackEvent.PAUSED)

    def resume(self):
        self.report(PlaybackEvent.RESUMED)

    def get_track_length(self) -> int:
        return 0

    def get_track_position(self) -> int:
        return 0

    def set_track_position(self, milliseconds: int) -> None:
        pass


# ---------------------------------------------------------------------------
# Tests for MediaBackend
# ---------------------------------------------------------------------------

class TestMediaBackend(unittest.TestCase):
    """Tests for MediaBackend base class."""

    def setUp(self) -> None:
        self.backend = _ConcreteMediaBackend()

    def test_init_defaults(self) -> None:
        """MediaBackend initialises with default config and a FakeBus."""
        from ovos_utils.fakebus import FakeBus
        self.assertEqual(self.backend.config, {})
        self.assertFalse(self.backend.supports_mime_hints)
        self.assertIsInstance(self.backend.bus, FakeBus)

    def test_init_custom_config(self) -> None:
        backend = _ConcreteMediaBackend(config={"key": "val"})
        self.assertEqual(backend.config["key"], "val")

    def test_init_accepts_custom_bus(self) -> None:
        """bus= is accepted and stored as-is - it is a plugin-private
        transport, not part of the state contract."""
        custom_bus = MagicMock()
        backend = _ConcreteMediaBackend(config={}, bus=custom_bus)
        self.assertIs(backend.bus, custom_bus)

    def test_bus_is_never_used_for_state_by_default(self) -> None:
        """Constructing standalone with no bus argument must not touch a
        real messagebus - the default FakeBus is inert."""
        backend = _ConcreteMediaBackend()
        self.assertTrue(hasattr(backend.bus, "emit"))

    def test_load_track_returns_bool(self) -> None:
        self.assertTrue(self.backend.load_track("file:///test.mp3"))

    def test_load_track_with_metadata(self) -> None:
        self.backend.load_track("file:///test.mp3", metadata={"title": "Test"})
        self.assertEqual(self.backend.meta["title"], "Test")

    def test_report_noops_without_reporter(self) -> None:
        """report() must not raise and must not touch anything when unbound."""
        # mutation check target: if report() silently swallowed events even
        # when bound (see test_report_delivers_event_to_bound_reporter) this
        # test alone would not catch it - it only proves the unbound path
        # is safe, which it is by construction (early return).
        self.backend.report(PlaybackEvent.TRACK_START, foo="bar")  # no raise

    def test_bind_event_reporter_delivers_event(self) -> None:
        """A bound reporter receives the exact event and kwargs reported."""
        received = []

        def reporter(event, **data):
            received.append((event, data))

        self.backend.bind_event_reporter(reporter)
        self.backend.report(PlaybackEvent.ERROR, error="boom", uri="file:///a.mp3")

        self.assertEqual(len(received), 1)
        event, data = received[0]
        self.assertIs(event, PlaybackEvent.ERROR)
        self.assertEqual(data, {"error": "boom", "uri": "file:///a.mp3"})

    def test_a_reporter_that_raises_does_not_raise_out_of_report(self) -> None:
        """A fault of the host's reporter stays in the log: the plugin's
        thread goes on, and the next event still reaches the reporter."""
        seen = []

        def reporter(event, **data):
            seen.append(event)
            if event is PlaybackEvent.TRACK_START:
                raise RuntimeError("host fault")

        self.backend.bind_event_reporter(reporter)
        with patch("ovos_plugin_manager.templates.media.LOG") as log:
            self.backend.report(PlaybackEvent.TRACK_START)
        log.exception.assert_called_once()
        self.assertIn("TRACK_START", log.exception.call_args[0][0])
        self.backend.report(PlaybackEvent.PAUSED)
        self.assertEqual(seen, [PlaybackEvent.TRACK_START,
                                PlaybackEvent.PAUSED])

    def test_a_reporter_that_raises_inside_stop_lets_the_stop_end(self) -> None:
        """stop() of a backend that reports from inside ``_stop`` returns
        True when the reporter raises: the player did stop."""
        self.backend.bind_event_reporter(MagicMock())
        self.backend.play()
        self.backend.bind_event_reporter(
            MagicMock(side_effect=RuntimeError("host fault")))
        self.assertTrue(self.backend.stop())

    def test_bind_event_reporter_delivers_via_play(self) -> None:
        """play() reports TRACK_START through the bound reporter."""
        reporter = MagicMock()
        self.backend.bind_event_reporter(reporter)
        self.backend.play()
        reporter.assert_called_once_with(PlaybackEvent.TRACK_START)

    def test_reporter_with_kwargs_signature_receives_any_event(self) -> None:
        """A reporter declared as (event, **kwargs) - the loosest normative
        shape - must receive every event/data combination reported,
        including the uri staleness-check hint on END_OF_MEDIA."""
        received = []

        def r(event, **kwargs):
            received.append((event, kwargs))

        self.backend.bind_event_reporter(r)
        self.backend.report(PlaybackEvent.PAUSED)
        self.backend.report(PlaybackEvent.ERROR, error="disk full", uri="file:///a.mp3")
        self.backend.report(PlaybackEvent.END_OF_MEDIA, uri="file:///test.mp3")

        self.assertEqual(received, [
            (PlaybackEvent.PAUSED, {}),
            (PlaybackEvent.ERROR, {"error": "disk full", "uri": "file:///a.mp3"}),
            (PlaybackEvent.END_OF_MEDIA, {"uri": "file:///test.mp3"}),
        ])

    def test_reporter_with_named_error_kwarg_receives_error_event(self) -> None:
        """A reporter that only names the keywords it cares about - e.g.
        (event, error=None, uri=None) - must still work for PlaybackEvent.ERROR,
        proving the call convention is positional-event + keyword-data."""
        received = []

        def r(event, error=None, uri=None):
            received.append((event, error))

        self.backend.bind_event_reporter(r)
        self.backend.report(PlaybackEvent.ERROR, error="disk full", uri="file:///a.mp3")

        self.assertEqual(received, [(PlaybackEvent.ERROR, "disk full")])

    def test_error_payload_shape_is_normative(self) -> None:
        """PlaybackEvent.ERROR is always reported with an 'error' kwarg
        whose value is a string, plus the track's 'uri'."""
        reporter = MagicMock()
        self.backend.bind_event_reporter(reporter)

        try:
            raise RuntimeError("player crashed")
        except RuntimeError as exc:
            self.backend.report(PlaybackEvent.ERROR, error=str(exc), uri="file:///a.mp3")

        reporter.assert_called_once_with(PlaybackEvent.ERROR, error="player crashed", uri="file:///a.mp3")
        _, kwargs = reporter.call_args
        self.assertEqual(set(kwargs), {"error", "uri"})
        self.assertIsInstance(kwargs["error"], str)

    def test_capability_defaults(self) -> None:
        self.assertFalse(MediaBackend.can_seek)
        self.assertTrue(MediaBackend.can_pause)
        self.assertFalse(MediaBackend.is_remote)

    def test_lower_and_restore_volume_default_noop(self) -> None:
        """Default volume duck hooks exist and do nothing when unimplemented."""
        self.backend.lower_volume()
        self.backend.restore_volume()  # no raise, no override needed

    def test_track_info_default_empty(self) -> None:
        fresh = _ConcreteMediaBackend()
        self.assertEqual(fresh.track_info(), {})

    def test_track_info_returns_meta(self) -> None:
        self.backend.meta = {"artist": "Test Artist"}
        self.assertEqual(self.backend.track_info()["artist"], "Test Artist")

    def test_shutdown_calls_stop(self) -> None:
        reporter = MagicMock()
        self.backend.bind_event_reporter(reporter)
        self.backend.shutdown()
        reporter.assert_called_once_with(PlaybackEvent.STOPPED, uri=None)

    def test_no_deleted_v1_verbs(self) -> None:
        """v1 bus-coupled verbs must not survive on the v2 template."""
        for name in ("ocp_start", "ocp_stop", "ocp_pause", "ocp_resume",
                     "ocp_error", "set_track_start_callback",
                     "seek_forward", "seek_backward", "playback_time"):
            self.assertFalse(hasattr(MediaBackend, name),
                              f"{name} should have been removed in v2")

    def test_stop_is_concrete_and_underscore_stop_is_abstract(self) -> None:
        """stop() is now the concrete template method; _stop() is what
        plugins must implement."""
        self.assertNotIn("stop", MediaBackend.__abstractmethods__)
        self.assertIn("stop", dir(MediaBackend))
        self.assertFalse(getattr(MediaBackend.stop, "__isabstractmethod__", False))
        self.assertIn("_stop", MediaBackend.__abstractmethods__)

    def test_abstract_verbs_cannot_be_instantiated_without_them(self) -> None:
        """Omitting an abstract verb must prevent instantiation."""
        class _Incomplete(MediaBackend):
            def supported_uris(self):
                return []

            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

            def _stop(self):
                return True

            def pause(self):
                pass

            # resume deliberately missing - get/set_track_position are
            # concrete defaults in v2 (see test_position_trio_concrete_defaults)
            # and must NOT be required here.

        with self.assertRaises(TypeError):
            _Incomplete()

    def test_position_trio_concrete_defaults(self) -> None:
        """get_track_length/get_track_position/set_track_position are
        concrete on the base class: None for the getters, a no-op for the
        setter, since can_seek defaults to False.

        None and -1 are different answers. None is "nothing is playing, so
        there is no position or duration to report". -1 is get_track_length's
        answer for something that IS playing and has no finite duration, a
        live stream. A backend that never tracks either reports None.
        """
        class _NoSeek(MediaBackend):
            def supported_uris(self):
                return []

            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

            def _stop(self):
                return True

            def pause(self):
                pass

            def resume(self):
                pass
            # get_track_length/get_track_position/set_track_position NOT overridden

        backend = _NoSeek()
        self.assertFalse(backend.can_seek)
        self.assertIsNone(backend.get_track_length())
        self.assertIsNone(backend.get_track_position())
        backend.set_track_position(5000)  # no-op, must not raise

    def test_a_live_stream_reports_a_position_and_minus_one_length(self) -> None:
        """The distinction the contract turns on, and the reason two
        sentinels are needed rather than one.

        A live stream IS playing, so it has an elapsed position -- None
        would be wrong. It has no end, so its length is -1 -- None would be
        wrong there too, because None already means "nothing is playing".
        A consumer that collapsed the two could not tell a live stream from
        a stopped player.
        """
        class _LiveStream(MediaBackend):
            def supported_uris(self):
                return ["http", "https"]

            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

            def _stop(self):
                return True

            def pause(self):
                pass

            def resume(self):
                pass

            def get_track_length(self):
                return -1          # playing, but no finite duration

            def get_track_position(self):
                return 42_000      # and it still has an elapsed position

        backend = _LiveStream()
        self.assertEqual(backend.get_track_length(), -1)
        self.assertEqual(backend.get_track_position(), 42_000)
        self.assertIsNotNone(backend.get_track_position(),
                             "a live stream has a position")

    def test_zero_is_a_position_and_not_an_unknown(self) -> None:
        """The start of a track is 0, and 0 is not None.

        A consumer that coalesces with ``or`` cannot tell them apart and
        would treat the first millisecond of every track as unknown, so the
        contract says test ``is None``. This pins the value the template
        hands such a consumer.
        """
        class _AtTheStart(MediaBackend):
            def supported_uris(self):
                return []

            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

            def _stop(self):
                return True

            def pause(self):
                pass

            def resume(self):
                pass

            def get_track_position(self):
                return 0

        backend = _AtTheStart()
        self.assertEqual(backend.get_track_position(), 0)
        self.assertIsNotNone(backend.get_track_position())

    def test_stop_sets_flag_before_delegating_to_stop_impl(self) -> None:
        """Concrete stop() must set _stop_requested=True BEFORE calling
        _stop(), so a backend's _stop() implementation - or anything it
        triggers synchronously - can already see the flag as True."""
        seen_flag_during_stop = []

        class _RecordingStop(MediaBackend):
            def supported_uris(self):
                return []

            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

            def _stop(self):
                seen_flag_during_stop.append(self._stop_requested)
                return True

            def pause(self):
                pass

            def resume(self):
                pass

        backend = _RecordingStop()
        self.assertFalse(backend._stop_requested)
        backend.stop()
        self.assertEqual(seen_flag_during_stop, [True])

    def test_report_track_end_maps_error(self) -> None:
        """report_track_end(error=...) reports ERROR with a stringified
        error and the given uri, regardless of _stop_requested."""
        reporter = MagicMock()
        self.backend.bind_event_reporter(reporter)
        self.backend._stop_requested = True  # must not win over error

        self.backend.report_track_end(uri="file:///bad.mp3", error=RuntimeError("nonzero exit"))

        reporter.assert_called_once_with(PlaybackEvent.ERROR, error="nonzero exit", uri="file:///bad.mp3")

    def test_report_track_end_maps_stopped_when_explicit_stop_requested(self) -> None:
        """report_track_end() with no error, after stop() was called,
        reports STOPPED."""
        reporter = MagicMock()
        self.backend.bind_event_reporter(reporter)
        self.backend.stop()  # sets _stop_requested via the real _stop()
        reporter.reset_mock()  # ignore whatever _stop()'s own report did

        self.backend._stop_requested = True  # simulate an exit callback firing later
        self.backend.report_track_end(uri="file:///test.mp3")

        reporter.assert_called_once_with(PlaybackEvent.STOPPED, uri="file:///test.mp3")

    def test_report_track_end_maps_end_of_media_by_default(self) -> None:
        """report_track_end() with no error and no prior stop() reports
        END_OF_MEDIA - a natural end."""
        reporter = MagicMock()
        self.backend.bind_event_reporter(reporter)
        self.assertFalse(self.backend._stop_requested)

        self.backend.report_track_end(uri="file:///test.mp3")

        reporter.assert_called_once_with(PlaybackEvent.END_OF_MEDIA, uri="file:///test.mp3")

    def test_report_track_end_always_clears_stop_requested_flag(self) -> None:
        """Whichever branch report_track_end takes, _stop_requested must
        end up False.

        This covers the three branches of report_track_end and nothing more.
        It does NOT establish that a stale flag cannot leak into the next
        track: the leak happens on the paths that never reach this function,
        and those are covered by
        ``TestStopRequestedFlagCannotGoStale`` below.
        """
        # error branch
        self.backend._stop_requested = True
        self.backend.report_track_end(error=RuntimeError("boom"))
        self.assertFalse(self.backend._stop_requested)

        # stopped branch
        self.backend._stop_requested = True
        self.backend.report_track_end()
        self.assertFalse(self.backend._stop_requested)

        # end-of-media branch (flag already False, must remain False)
        self.backend.report_track_end()
        self.assertFalse(self.backend._stop_requested)


    def test_seekable_backend_overrides_position_trio(self) -> None:
        """A backend that supports seeking overrides all three and sets
        can_seek=True; the default None/no-op behaviour must not leak
        through."""
        class _Seekable(MediaBackend):
            can_seek = True

            def __init__(self, config=None):
                super().__init__(config)
                self._pos = 0

            def supported_uris(self):
                return []

            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

            def _stop(self):
                return True

            def pause(self):
                pass

            def resume(self):
                pass

            def get_track_length(self):
                return 60000

            def get_track_position(self):
                return self._pos

            def set_track_position(self, milliseconds):
                self._pos = milliseconds

        backend = _Seekable()
        self.assertTrue(backend.can_seek)
        self.assertEqual(backend.get_track_length(), 60000)
        backend.set_track_position(1234)
        self.assertEqual(backend.get_track_position(), 1234)


class TestEndEventsRequireUri(unittest.TestCase):
    """END_OF_MEDIA and ERROR without a uri cannot be staleness-checked by
    the daemon, so report() drops them with an error log."""

    def setUp(self) -> None:
        self.backend = _ConcreteMediaBackend()
        self.reporter = MagicMock()
        self.backend.bind_event_reporter(self.reporter)

    def test_end_events_without_uri_are_dropped_and_logged(self) -> None:
        cases = [
            (PlaybackEvent.END_OF_MEDIA, {}),
            (PlaybackEvent.END_OF_MEDIA, {"uri": None}),
            (PlaybackEvent.END_OF_MEDIA, {"uri": ""}),
            (PlaybackEvent.ERROR, {"error": "boom"}),
            (PlaybackEvent.ERROR, {"error": "boom", "uri": ""}),
        ]
        for event, data in cases:
            with self.subTest(event=event, data=data):
                self.reporter.reset_mock()
                with patch("ovos_plugin_manager.templates.media.LOG") as log:
                    self.backend.report(event, **data)
                self.reporter.assert_not_called()
                log.error.assert_called_once()
                message = log.error.call_args[0][0]
                self.assertIn("_ConcreteMediaBackend", message)
                self.assertIn(str(event), message)

    def test_report_track_end_without_uri_is_dropped(self) -> None:
        with patch("ovos_plugin_manager.templates.media.LOG") as log:
            self.backend.report_track_end()
            self.backend.report_track_end(error=RuntimeError("boom"))
        self.reporter.assert_not_called()
        self.assertEqual(log.error.call_count, 2)

    def test_end_events_with_uri_are_forwarded_unchanged(self) -> None:
        self.backend.report(PlaybackEvent.END_OF_MEDIA, uri="file:///a.mp3")
        self.backend.report(PlaybackEvent.ERROR, error="boom", uri="file:///a.mp3")
        self.assertEqual(self.reporter.call_args_list, [
            call(PlaybackEvent.END_OF_MEDIA, uri="file:///a.mp3"),
            call(PlaybackEvent.ERROR, error="boom", uri="file:///a.mp3"),
        ])

    def test_other_events_without_uri_are_forwarded(self) -> None:
        others = [e for e in PlaybackEvent
                  if e not in (PlaybackEvent.END_OF_MEDIA, PlaybackEvent.ERROR)]
        self.assertEqual(len(others), 4)
        for event in others:
            self.backend.report(event)
        self.assertEqual(self.reporter.call_args_list,
                         [call(event) for event in others])


class TestStopRequestedFlagCannotGoStale(unittest.TestCase):
    """The two paths that set ``_stop_requested`` and never clear it.

    ``stop()`` records the flag so a later ``report_track_end`` from an exit
    callback can tell a requested stop from a natural end. Only
    ``report_track_end`` cleared it, so any path that set the flag and never
    reached that function left it set, and the NEXT natural end reported
    ``STOPPED``.

    That matters more than a wrong label. ``STOPPED`` and ``END_OF_MEDIA``
    are the two facts that decide whether the playlist advances, and this
    template's design is that the plugin reports the fact and the daemon
    does not second-guess it. A stale flag therefore stops the playlist with
    nothing in the log to say why.
    """

    class _Backend(MediaBackend):
        def __init__(self, stop_ok=True, config=None):
            super().__init__(config=config)
            self.stop_ok = stop_ok

        def supported_uris(self):
            return ["file"]

        def load_track(self, uri, metadata=None):
            self.report(PlaybackEvent.TRACK_START, uri=uri)
            return True

        def play(self):
            pass

        def _stop(self):
            if isinstance(self.stop_ok, BaseException):
                raise self.stop_ok
            return self.stop_ok

        def pause(self):
            pass

        def resume(self):
            pass

    def _bind(self, stop_ok=True):
        seen = []
        backend = self._Backend(stop_ok=stop_ok)
        backend.bind_event_reporter(lambda event, **data: seen.append(event))
        return backend, seen

    def test_a_stop_that_did_not_take_leaves_no_flag(self):
        """``_stop()`` returned False, so no stop is pending and the track's
        own natural end is a natural end."""
        backend, seen = self._bind(stop_ok=False)
        backend.load_track("file://a")
        backend.play()
        self.assertFalse(backend.stop(), "the fixture's _stop returns False")
        self.assertFalse(backend._stop_requested,
                         "a stop that did not take left the flag set")
        seen.clear()
        backend.report_track_end(uri="file://a")
        self.assertEqual(seen, [PlaybackEvent.END_OF_MEDIA])

    def test_a_stop_that_raised_leaves_no_flag(self):
        """``_stop()`` raised, so the stop did not take either. The flag is
        cleared on this path for the same reason as on the False path, and
        the exception still reaches the caller."""
        backend, seen = self._bind(stop_ok=RuntimeError("the backend is gone"))
        backend.load_track("file://a")
        backend.play()
        with self.assertRaises(RuntimeError):
            backend.stop()
        self.assertFalse(backend._stop_requested,
                         "a stop that raised left the flag set")
        seen.clear()
        backend.report_track_end(uri="file://a")
        self.assertEqual(seen, [PlaybackEvent.END_OF_MEDIA])

    def test_the_flag_does_not_cross_a_track_boundary(self):
        """A stop whose track never reached ``report_track_end``, then the
        next track loads, plays and ends by itself."""
        backend, seen = self._bind()
        backend.load_track("file://a")
        backend.play()
        backend.stop()
        backend.load_track("file://b")          # TRACK_START clears it
        backend.play()
        self.assertFalse(backend._stop_requested,
                         "the flag crossed into the next track")
        seen.clear()
        backend.report_track_end(uri="file://b")
        self.assertEqual(seen, [PlaybackEvent.END_OF_MEDIA])

    def test_track_start_clears_the_flag_with_no_reporter_bound(self):
        """The clear is internal state, not a report, so it happens even
        when nothing is listening. Placed before ``report``'s unbound early
        return for this reason."""
        backend = self._Backend()
        backend.load_track("file://a")
        backend.play()
        backend.stop()
        self.assertTrue(backend._stop_requested)
        backend.load_track("file://b")          # reports TRACK_START
        self.assertFalse(backend._stop_requested)

    def test_the_control_a_stop_that_took_still_reports_stopped(self):
        """The control that keeps the two cases above from being a
        regression: a real stop must still report STOPPED, or the fix would
        have removed the feature rather than the leak."""
        backend, seen = self._bind()
        backend.load_track("file://a")
        backend.play()
        self.assertTrue(backend.stop())
        self.assertTrue(backend._stop_requested,
                        "a stop that took must still be pending")
        seen.clear()
        backend.report_track_end(uri="file://a")
        self.assertEqual(seen, [PlaybackEvent.STOPPED])

    def test_the_control_a_natural_end_with_no_stop_at_all(self):
        """The reviewer's own control: the same call in the same state, with
        a clean flag."""
        backend, seen = self._bind()
        backend.load_track("file://a")
        backend.play()
        seen.clear()
        backend.report_track_end(uri="file://a")
        self.assertEqual(seen, [PlaybackEvent.END_OF_MEDIA])



TRACK_START = PlaybackEvent.TRACK_START
STOPPED = PlaybackEvent.STOPPED
END_OF_MEDIA = PlaybackEvent.END_OF_MEDIA
HELPER = "MediaBackend-late-stop"


class _Player(MediaBackend):
    """A backend whose player the test drives by hand.

    ``stop_results`` gives the result of each ``_stop()`` call, and the last
    one repeats: a bool, an exception to raise, or a callable to run."""

    def __init__(self, *stop_results):
        super().__init__()
        self.stop_results = list(stop_results or (True,))
        self.stop_threads = []
        self.seen = []
        self.uri = None
        self.bind_event_reporter(
            lambda event, **data: self.seen.append((event, data.get("uri"))))

    def supported_uris(self):
        return ["file"]

    def load_track(self, uri, metadata=None):
        self.uri = uri
        return True

    def play(self):
        pass

    def pause(self):
        pass

    def resume(self):
        pass

    def _stop(self):
        self.stop_threads.append(threading.current_thread().name)
        result = self.stop_results[0]
        if len(self.stop_results) > 1:
            self.stop_results.pop(0)
        if isinstance(result, BaseException):
            raise result
        return result() if callable(result) else result

    def start(self, uri):
        self.load_track(uri)
        self.play()

    def confirm_start(self):
        """The player reports the start, as its watcher thread does."""
        self.report(TRACK_START, uri=self.uri)

    def join_helper(self):
        self._late_stop.join(5)
        assert not self._late_stop.is_alive(), "the helper did not end"


class _LegacyPlayer(_Player):
    """A legacy AudioBackend class that shares a backend base class: it
    does not call ``MediaBackend.__init__``."""

    def __init__(self, *stop_results):
        self.stop_results = list(stop_results)
        self.stop_threads = []
        self.uri = None
        self._event_reporter = None
        self._stop_requested = False


class TestStopBeforeTheStart(unittest.TestCase):
    """``stop()`` ends the current play, also when the player confirms its
    start afterwards."""

    A = "file://a"
    B = "file://b"
    CLOCK = "ovos_plugin_manager.templates.media.monotonic"

    def test_a_late_start_is_not_forwarded_and_the_player_is_stopped_again(self):
        """A remote player: nothing to stop at first, then it starts."""
        player = _Player(False, True)
        player.start(self.A)
        self.assertFalse(player.stop())
        player.confirm_start()
        player.join_helper()
        self.assertEqual(player.seen, [])
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])
        self.assertTrue(player._late_stop.daemon)
        player.report_track_end(uri=self.A)
        self.assertEqual(player.seen, [(STOPPED, self.A)])

    def test_the_first_late_start_spends_the_stop(self):
        """A second TRACK_START is a start that nobody stopped, and a stop
        of it that does not take leaves its end as it is."""
        player = _Player(False, True, False)
        player.start(self.A)
        player.stop()
        player.confirm_start()
        player.join_helper()
        player.confirm_start()
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])
        self.assertFalse(player.stop())
        player.report_track_end(uri=self.A)
        self.assertEqual(player.seen, [(TRACK_START, self.A),
                                       (END_OF_MEDIA, self.A)])

    def test_a_late_start_inside_the_window_is_stopped(self):
        player = _Player(False, True)
        player.start(self.A)
        with patch(self.CLOCK, return_value=1000.0):
            player.stop()
        with patch(self.CLOCK, return_value=1029.0):
            player.confirm_start()
        player.join_helper()
        self.assertEqual(player.seen, [])
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])

    def test_a_start_after_the_window_is_forwarded(self):
        """A start request is not in flight for 31 seconds: another
        application started the player."""
        player = _Player(False, True)
        player.start(self.A)
        with patch(self.CLOCK, return_value=1000.0):
            player.stop()
        with patch(self.CLOCK, return_value=1031.0):
            player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.A)])
        self.assertEqual(player.stop_threads, ["MainThread"])
        self.assertIsNone(player._late_stop)

    def test_a_stop_of_a_started_play_leaves_nothing_pending(self):
        """The user starts the player again from another application."""
        player = _Player(True)
        player.start(self.A)
        player.confirm_start()
        self.assertTrue(player.stop())
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.A)] * 2)
        self.assertEqual(player.stop_threads, ["MainThread"])
        self.assertIsNone(player._late_stop)

    def test_a_stop_with_no_play_leaves_nothing_pending(self):
        player = _Player(False)
        self.assertFalse(player.stop())
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, None)])
        self.assertEqual(player.stop_threads, ["MainThread"])

    def test_a_stop_that_took_reports_stopped_after_a_late_start(self):
        """A local player: the stop took, and the start event was in
        flight."""
        player = _Player(True, False)
        player.start(self.A)
        self.assertTrue(player.stop())
        player.confirm_start()
        player.join_helper()
        player.report_track_end(uri=self.A)
        self.assertEqual(player.seen, [(STOPPED, self.A)])

    def test_a_stopped_report_before_the_late_start_is_not_doubled(self):
        """``_stop()`` reports STOPPED itself, and the start report of the
        same play comes after it."""
        player = _Player()
        player.stop_results = [
            lambda: player.report(STOPPED, uri=self.A) or True, False]
        player.start(self.A)
        self.assertTrue(player.stop())
        player.confirm_start()
        player.join_helper()
        self.assertEqual(player.seen, [(STOPPED, self.A)])

    def test_a_backend_that_reports_no_late_start_gets_no_second_stop(self):
        player = _Player()
        player.stop_results = [
            lambda: player.report(STOPPED, uri=self.A) or True]
        player.start(self.A)
        player.confirm_start()
        self.assertTrue(player.stop())
        self.assertEqual(player.seen, [(TRACK_START, self.A), (STOPPED, self.A)])
        self.assertEqual(player.stop_threads, ["MainThread"])
        self.assertIsNone(player._late_stop)

    def test_the_next_load_track_opens_a_new_play(self):
        player = _Player(False, True)
        player.start(self.A)
        player.stop()
        player.confirm_start()
        player.join_helper()
        player.report_track_end(uri=self.A)
        player.start(self.B)
        player.confirm_start()
        player.report_track_end(uri=self.B)
        self.assertEqual(player.seen, [(STOPPED, self.A), (TRACK_START, self.B),
                                       (END_OF_MEDIA, self.B)])

    def test_play_alone_opens_a_new_play(self):
        player = _Player()
        player.start(self.A)
        player.confirm_start()
        self.assertTrue(player.stop())
        player.play()
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.A)] * 2)
        self.assertEqual(player.stop_threads, ["MainThread"])

    def test_the_last_verb_decides(self):
        """load_track, stop, play: the play() call asks for a start."""
        player = _Player(False)
        player.load_track(self.A)
        self.assertFalse(player.stop())
        player.play()
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.A)])
        self.assertIsNone(player._late_stop)

    def test_a_stop_that_did_not_take_on_a_started_track_changes_nothing(self):
        player = _Player(False)
        player.start(self.A)
        player.confirm_start()
        self.assertFalse(player.stop())
        player.confirm_start()
        player.report_track_end(uri=self.A)
        self.assertEqual(player.seen, [(TRACK_START, self.A)] * 2
                         + [(END_OF_MEDIA, self.A)])
        self.assertEqual(player.stop_threads, ["MainThread"])
        self.assertIsNone(player._late_stop)

    def test_a_stop_that_raised_on_a_started_track_changes_nothing(self):
        player = _Player(RuntimeError("the player is gone"))
        player.start(self.A)
        player.confirm_start()
        with self.assertRaises(RuntimeError):
            player.stop()
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.A)] * 2)
        self.assertIsNone(player._late_stop)

    def test_a_stop_that_raised_before_the_start_still_ends_the_play(self):
        player = _Player(RuntimeError("no media session"), True)
        player.start(self.A)
        with self.assertRaises(RuntimeError):
            player.stop()
        player.confirm_start()
        player.join_helper()
        self.assertEqual(player.seen, [])
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])

    def test_the_second_stop_runs_with_no_reporter_bound(self):
        player = _Player(False, True)
        player._event_reporter = None
        player.start(self.A)
        player.stop()
        player.confirm_start()
        player.join_helper()
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])

    def test_a_failed_second_stop_is_logged_and_the_next_play_works(self):
        player = _Player(False, RuntimeError("the player is gone"), True)
        unhandled = []
        with patch("threading.excepthook", unhandled.append), \
                patch("ovos_plugin_manager.templates.media.LOG") as log:
            player.start(self.A)
            player.stop()
            player.confirm_start()
            player.join_helper()
        self.assertEqual(unhandled, [])
        self.assertEqual(log.exception.call_count, 1)
        self.assertIn("_Player", log.exception.call_args[0][0])
        player.start(self.B)
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.B)])

    def _player_with_a_held_second_stop(self):
        """The second ``_stop()`` waits in the helper until ``release``."""
        entered, release = threading.Event(), threading.Event()
        order = []

        def held_stop():
            entered.set()
            release.wait(5)
            order.append("second stop returned")
            return True

        player = _Player(False, held_stop, True)
        self.addCleanup(release.set)
        player.start(self.A)
        player.stop()
        player.confirm_start()
        self.assertTrue(entered.wait(5), "the helper did not call _stop()")
        return player, release, order

    def test_one_helper_at_a_time(self):
        player, release, _ = self._player_with_a_held_second_stop()
        helper = player._late_stop
        player.confirm_start()
        self.assertIs(player._late_stop, helper)
        release.set()
        player.join_helper()
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])
        self.assertEqual(player.seen, [])

    def test_the_next_play_waits_for_the_second_stop(self):
        """The stop of the old play never lands on the new one."""
        player, release, order = self._player_with_a_held_second_stop()

        def next_play():
            player.load_track(self.B)
            order.append("load_track ran")
            player.play()

        host = threading.Thread(target=next_play, daemon=True)
        host.start()
        host.join(0.3)
        self.assertTrue(host.is_alive(), "load_track() did not wait")
        release.set()
        host.join(5)
        self.assertEqual(order, ["second stop returned", "load_track ran"])
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.B)])

    def test_a_second_helper_for_the_same_play_calls_nothing(self):
        """Two player threads report the same late start at one time."""
        player, release, _ = self._player_with_a_held_second_stop()
        second = threading.Thread(target=player._stop_late_start,
                                  args=(player._play_id,), daemon=True)
        second.start()
        release.set()
        second.join(5)
        player.join_helper()
        self.assertFalse(second.is_alive())
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])
        self.assertEqual(player.seen, [])

    def test_a_helper_of_an_older_play_does_not_hide_the_next_late_start(self):
        player = _Player(False, False, True)
        player.start(self.A)
        player.stop()
        with player._play_lock:
            player.confirm_start()
            older = player._late_stop
            player.start(self.B)
            player.stop()
            player.confirm_start()
        older.join(5)
        player.join_helper()
        self.assertFalse(older.is_alive())
        self.assertIsNot(player._late_stop, older)
        self.assertEqual(player.stop_threads, ["MainThread", "MainThread", HELPER])
        self.assertEqual(player.seen, [])

    def test_a_late_start_report_that_races_the_next_play(self):
        """The host opens the next play after report() found the late start
        and before the helper runs: the next play is not stopped."""
        for confirmed in ("before the helper runs", "after the helper ran"):
            with self.subTest(next_play_confirmed=confirmed):
                self._race_the_next_play(confirmed == "before the helper runs")

    def _race_the_next_play(self, confirm_before_the_helper):
        player = _Player(False, True)
        player.start(self.A)
        self.assertFalse(player.stop())
        found, go = threading.Event(), threading.Event()
        self.addCleanup(go.set)

        def held_log(message):
            found.set()
            go.wait(5)

        with patch("ovos_plugin_manager.templates.media.LOG.debug", held_log):
            late = threading.Thread(target=player.report, args=(TRACK_START,),
                                    kwargs={"uri": self.A}, daemon=True)
            late.start()
            self.assertTrue(found.wait(5))
            player.start(self.B)
            if confirm_before_the_helper:
                player.report(TRACK_START, uri=self.B)
            go.set()
            late.join(5)
        player.join_helper()
        if not confirm_before_the_helper:
            player.report(TRACK_START, uri=self.B)
        player.report_track_end(uri=self.B)
        self.assertEqual(player.stop_threads, ["MainThread"])
        self.assertEqual(player.seen, [(TRACK_START, self.B),
                                       (END_OF_MEDIA, self.B)])

    def test_a_late_start_during_a_slow_stop_that_did_not_take(self):
        """stop() is inside _stop() when the start arrives. The helper
        stops the track, so its end is a STOPPED."""
        player = _Player()

        def slow_stop():
            player.confirm_start()
            player.join_helper()
            return False

        player.stop_results = [slow_stop, True]
        player.start(self.A)
        self.assertFalse(player.stop())
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])
        player.report_track_end(uri=self.A)
        self.assertEqual(player.seen, [(STOPPED, self.A)])

    def test_a_host_that_opens_a_play_from_the_report_of_the_second_stop(self):
        """The helper holds the lock while _stop() reports, and the host
        opens the next play from that report, on the same thread. That play
        starts there, so a start after its stop is forwarded."""
        player = _Player()
        player.stop_results = [
            False, lambda: player.report(STOPPED, uri=self.A) or True, True]

        def host(event, **data):
            player.seen.append((event, data.get("uri")))
            if (event, data.get("uri")) == (STOPPED, self.A):
                player.start(self.B)
                player.report(TRACK_START, uri=self.B)

        player.bind_event_reporter(host)
        player.start(self.A)
        self.assertFalse(player.stop())
        player.confirm_start()
        player.join_helper()
        self.assertEqual(player.seen, [(STOPPED, self.A), (TRACK_START, self.B)])
        self.assertTrue(player.stop())
        player.confirm_start()
        player.join_helper()
        self.assertEqual(player.stop_threads, ["MainThread", HELPER, "MainThread"])
        self.assertEqual(player.seen[-1], (TRACK_START, self.B))

    def test_a_stop_that_did_not_take_ignores_the_late_stop_of_an_older_play(self):
        player = _Player(False, True, False)
        player.start(self.A)
        player.stop()
        player.confirm_start()
        player.join_helper()
        player.start(self.B)
        self.assertFalse(player.stop())
        player.report_track_end(uri=self.B)
        self.assertEqual(player.seen, [(END_OF_MEDIA, self.B)])

    def test_a_late_stop_that_raises_spends_the_stop(self):
        def broken():
            raise RuntimeError("player is gone")

        player = _Player()
        player.stop_results = [False, broken]
        player.start(self.A)
        player.stop()
        player.confirm_start()
        player.join_helper()
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.A)])
        self.assertEqual(player.stop_threads, ["MainThread", HELPER])

    def test_stop_marks_the_play_that_is_current_when_it_begins(self):
        """Another thread opens the next play while _stop() runs."""
        player = _Player()
        player.stop_results = [lambda: player.load_track(self.B)]
        player.start(self.A)
        self.assertTrue(player.stop())
        player.confirm_start()
        self.assertEqual(player.seen, [(TRACK_START, self.B)])
        self.assertEqual(player.stop_threads, ["MainThread"])

    def test_a_helper_of_an_older_play_calls_nothing(self):
        player = _Player(False)
        player.start(self.A)
        player.stop()
        stopped_play = player._play_id
        player.start(self.B)
        player._stop_late_start(stopped_play)
        self.assertEqual(player.stop_threads, ["MainThread"])

    def test_the_lock_is_free_while_a_verb_runs(self):
        """A slow play() blocks neither stop() nor the helper."""
        in_play, release = threading.Event(), threading.Event()
        self.addCleanup(release.set)

        class SlowPlay(_Player):
            def play(self):
                in_play.set()
                release.wait(5)

        player = SlowPlay()
        host = threading.Thread(target=player.play, daemon=True)
        host.start()
        self.assertTrue(in_play.wait(5))
        self.assertTrue(player._play_lock.acquire(blocking=False))
        player._play_lock.release()
        self.assertTrue(player.stop())
        self.assertTrue(host.is_alive(), "play() ended before stop() returned")
        release.set()
        host.join(5)

    def test_shutdown_does_not_wait_for_the_helper(self):
        player, release, _ = self._player_with_a_held_second_stop()
        player.shutdown()
        self.assertTrue(player._late_stop.is_alive())
        self.assertEqual(player.stop_threads, ["MainThread", HELPER, "MainThread"])
        release.set()
        player.join_helper()

    def test_a_helper_that_wakes_after_shutdown_calls_nothing(self):
        player = _Player(False)
        player.start(self.A)
        player.stop()
        with player._play_lock:
            player.confirm_start()
            player.shutdown()
        player.join_helper()
        self.assertEqual(player.stop_threads, ["MainThread", "MainThread"])
        helper = player._late_stop
        player.confirm_start()
        self.assertIs(player._late_stop, helper)
        self.assertEqual(player.seen, [])


class TestStopDuringASwitch(unittest.TestCase):
    """One ``stop()`` can end two tracks: the host loads b while a plays,
    and stops before the player confirms the start of b."""

    A = "file://a"
    B = "file://b"
    C = "file://c"

    def switch(self, *stop_results):
        player = _Player(*stop_results)
        player.start(self.A)
        player.confirm_start()
        player.start(self.B)
        player.seen.clear()
        return player

    def test_both_ends_report_stopped_before_the_helper_runs(self):
        player = self.switch(True, False)
        helper, release = player._stop_late_start, threading.Event()
        player._stop_late_start = \
            lambda play: release.wait(5) and helper(play)
        self.assertTrue(player.stop())
        player.report_track_end(uri=self.A)
        player.confirm_start()
        player.report_track_end(uri=self.B)
        self.assertEqual(player.stop_threads, ["MainThread"])
        release.set()
        player.join_helper()
        self.assertEqual(player.seen, [(STOPPED, self.A), (STOPPED, self.B)])

    def test_the_new_track_ends_with_no_start(self):
        """The player drops the load of b and reports its end."""
        player = self.switch(True)
        self.assertTrue(player.stop())
        player.report_track_end(uri=self.A)
        player.report_track_end(uri=self.B)
        self.assertEqual(player.seen, [(STOPPED, self.A), (STOPPED, self.B)])
        self.assertIsNone(player._late_stop)

    def test_both_ends_report_stopped_after_the_helper_stopped_the_player(self):
        """A remote player: the first stop command did not take."""
        player = self.switch(False, True)
        self.assertFalse(player.stop())
        player.confirm_start()
        player.join_helper()
        player.report_track_end(uri=self.A)
        player.report_track_end(uri=self.B)
        self.assertEqual(player.seen, [(STOPPED, self.A), (STOPPED, self.B)])

    def test_the_next_play_ends_by_itself(self):
        for confirms in (True, False):
            with self.subTest(c_confirms_its_start=confirms):
                player = self.switch(True)
                player.stop()
                player.report_track_end(uri=self.A)
                player.report_track_end(uri=self.B)
                player.seen.clear()
                player.start(self.C)
                if confirms:
                    player.confirm_start()
                player.report_track_end(uri=self.C)
                self.assertEqual(player.seen[-1], (END_OF_MEDIA, self.C))

    def test_a_late_end_after_the_next_play_reports_stopped_one_time(self):
        """The host opens c before the player reports the end of a."""
        player = _Player(True)
        player.start(self.A)
        player.confirm_start()
        self.assertTrue(player.stop())
        player.start(self.C)
        player.seen.clear()
        player.report_track_end(uri=self.A)
        player.report_track_end(uri=self.C)
        self.assertEqual(player.seen, [(STOPPED, self.A),
                                       (END_OF_MEDIA, self.C)])

    def test_a_start_from_another_application_ends_by_itself(self):
        """The stop took, and the player starts again with no verb of the
        host: this start is forwarded, so its end is a natural end."""
        player = _Player(True)
        player.start(self.A)
        player.confirm_start()
        self.assertTrue(player.stop())
        player.report_track_end(uri=self.A)
        player.confirm_start()
        player.report_track_end(uri=self.A)
        self.assertEqual(player.seen, [
            (TRACK_START, self.A), (STOPPED, self.A),
            (TRACK_START, self.A), (END_OF_MEDIA, self.A)])

    def test_a_stop_that_did_not_take_holds_no_play(self):
        """Two ends after a stop that did not take: no start was in
        flight, so both are natural ends."""
        player = self.switch(False)
        self.assertFalse(player.stop())
        player.report_track_end(uri=self.A)
        player.report_track_end(uri=self.B)
        self.assertEqual(player.seen, [(END_OF_MEDIA, self.A),
                                       (END_OF_MEDIA, self.B)])


class TestPlayCount(unittest.TestCase):
    """``__init_subclass__`` wraps ``load_track`` and ``play`` so that the
    template counts the plays."""

    def test_load_track_then_play_is_one_play(self):
        player = _Player()
        player.load_track("file://a")
        self.assertEqual(player._play_id, 1)
        player.play()
        self.assertEqual(player._play_id, 1)
        player.load_track("file://b")
        self.assertEqual(player._play_id, 2)

    def test_play_after_stop_is_a_new_play(self):
        player = _Player()
        player.start("file://a")
        player.stop()
        player.play()
        self.assertEqual(player._play_id, 2)
        player.play()
        self.assertEqual(player._play_id, 2)

    def test_play_with_no_load_track_is_a_play(self):
        player = _Player()
        player.play()
        self.assertEqual(player._play_id, 1)

    def test_a_backend_that_starts_on_load_track(self):
        """An engine with no prepare step: TRACK_START comes from
        load_track(), before play(). The play counts as started."""
        class StartsOnLoad(_Player):
            def load_track(self, uri, metadata=None):
                self.uri = uri
                self.confirm_start()
                return True

        for took in (True, False):
            with self.subTest(stop_took=took):
                player = StartsOnLoad(took)
                player.start("file://a")
                self.assertEqual(player.stop(), took)
                player.confirm_start()
                self.assertEqual(player.seen,
                                 [(TRACK_START, "file://a")] * 2)
                self.assertEqual(player.stop_threads, ["MainThread"])
                self.assertIsNone(player._late_stop)

    def test_a_verb_reached_through_super_is_the_same_play(self):
        class Child(_Player):
            def load_track(self, uri, metadata=None):
                return super().load_track(uri, metadata)

            def play(self):
                super().play()

        child = Child()
        child.load_track("file://a")
        self.assertEqual(child._play_id, 1)
        child.stop()
        child.play()
        self.assertEqual(child._play_id, 2)

    def test_a_play_that_calls_load_track_is_two_plays(self):
        class LoadsInPlay(_Player):
            def play(self):
                self.load_track(self.uri)

        player = LoadsInPlay()
        player.play()
        self.assertEqual(player._play_id, 2)

    def test_an_inherited_verb_is_wrapped_one_time(self):
        class Child(_Player):
            pass

        self.assertIs(Child.play, _Player.play)
        child = Child()
        child.play()
        self.assertEqual(child._play_id, 1)

    def test_the_wrapper_keeps_signature_result_and_exception(self):
        result, error = object(), ValueError("not a uri")

        class Verbs(_Player):
            def load_track(self, uri, metadata=None):
                """Load it."""
                return result

            def play(self):
                raise error

        self.assertEqual(list(inspect.signature(Verbs.load_track).parameters),
                         ["self", "uri", "metadata"])
        self.assertEqual(Verbs.load_track.__name__, "load_track")
        self.assertEqual(Verbs.load_track.__doc__, "Load it.")
        player = Verbs()
        self.assertIs(player.load_track("file://a", metadata={}), result)
        with self.assertRaises(ValueError) as raised:
            player.play()
        self.assertIs(raised.exception, error)

    def test_a_family_marker_before_the_class_with_the_verbs(self):
        """The marker classes do not define the verbs, so they must not
        hide the verbs of a base class that comes later in the MRO."""
        class Audio(RemoteAudioPlayerBackend, _Player):
            pass

        self.assertIs(Audio.play, _Player.play)
        self.assertFalse(hasattr(RemoteAudioPlayerBackend.play, "opens_play"))
        player = Audio()
        player.play()
        self.assertEqual(player._play_id, 1)

    def test_a_mixin_that_is_not_a_backend_supplies_the_verbs(self):
        class Verbs:
            def load_track(self, uri, metadata=None):
                return True

            def play(self):
                pass

        class Backend(Verbs, AudioPlayerBackend):
            def supported_uris(self):
                return ["file"]

            def _stop(self):
                return True

            def pause(self):
                pass

            def resume(self):
                pass

        self.assertFalse(hasattr(Verbs.play, "opens_play"))
        backend = Backend()
        backend.load_track("file://a")
        backend.play()
        self.assertEqual(backend._play_id, 1)
        backend.stop()
        backend.play()
        self.assertEqual(backend._play_id, 2)

    def test_a_class_that_skips_the_template_constructor(self):
        legacy = _LegacyPlayer(False, True)
        legacy.start("file://a")
        self.assertFalse(legacy.stop())
        legacy.confirm_start()
        legacy.join_helper()
        self.assertEqual(legacy.stop_threads, ["MainThread", HELPER])

    def test_two_legacy_backends_share_no_state(self):
        """A slow second stop of one backend does not hold up the other."""
        in_stop, release = threading.Event(), threading.Event()
        self.addCleanup(release.set)
        returned = []

        def held_stop():
            in_stop.set()
            release.wait(5)
            returned.append(True)
            return True

        slow, other = _LegacyPlayer(False, held_stop), _LegacyPlayer(True)
        slow.start("file://a")
        slow.stop()
        slow.confirm_start()
        self.assertTrue(in_stop.wait(5), "the helper did not call _stop()")
        other.play()
        self.assertEqual(returned, [], "play() waited for the other backend")
        self.assertEqual((slow._play_id, other._play_id), (1, 1))
        self.assertEqual((slow._stopped_play, other._stopped_play), (1, 0))
        self.assertIsNone(other._late_stop)
        release.set()
        slow.join_helper()


class TestPlayAfterAnEnd(unittest.TestCase):
    """A host that calls play() with no load_track() (ovos-plugin-manager
    #511): after a natural end, play() opens the next play."""

    def _round(self, reload_between, end_event="end"):
        player = _Player(False)
        player.load_track("file://a")
        player.play()
        player.confirm_start()
        if end_event == "error":
            player.report(PlaybackEvent.ERROR, error="boom", uri="file://a")
        else:
            player.report_track_end(uri="file://a")
        if reload_between:
            player.load_track("file://a")
        player.play()
        player.stop()
        player.seen.clear()
        player.confirm_start()
        if player._late_stop:
            player.join_helper()
        return player

    def test_play_after_a_natural_end_gets_the_stop_before_start_rule(self):
        player = self._round(reload_between=False)
        self.assertEqual(player.seen, [])
        self.assertEqual(len(player.stop_threads), 2)

    def test_play_after_an_error_gets_the_stop_before_start_rule(self):
        player = self._round(reload_between=False, end_event="error")
        self.assertEqual(player.seen, [])
        self.assertEqual(len(player.stop_threads), 2)

    def test_the_control_with_a_load_track_between(self):
        player = self._round(reload_between=True)
        self.assertEqual(player.seen, [])
        self.assertEqual(len(player.stop_threads), 2)


class _RecordingBus:
    """Minimal FakeBus-shaped stand-in that records every emit() call, so
    tests can assert on exactly what a backend puts on its bus."""

    def __init__(self):
        self.emitted = []

    def emit(self, message):
        self.emitted.append(message)

    def on(self, *args, **kwargs):
        pass

    def remove(self, *args, **kwargs):
        pass


class TestNoStateEmission(unittest.TestCase):
    """The template must never emit ovos.common_play.* state itself - state
    flows exclusively through report()/bind_event_reporter(); the bus is a
    plugin-private transport for non-state concerns only."""

    def test_module_source_has_no_bus_emit_call(self) -> None:
        """The template must not call bus.emit() anywhere in its code - the
        only way it could put an ovos.common_play.* state message on the
        wire is through that call, and it must not exist at all."""
        import ovos_plugin_manager.templates.media as media_mod
        tree = ast.parse(inspect.getsource(media_mod))
        emit_calls = [
            node for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "emit"
        ]
        self.assertEqual(emit_calls, [])

    def test_driving_backend_through_full_lifecycle_emits_no_bus_messages(self) -> None:
        """play/pause/resume/stop/shutdown, exercised end to end with a
        recording bus attached, must produce zero bus.emit() calls - all
        state must flow through the bound event reporter instead."""
        bus = _RecordingBus()
        reporter = MagicMock()
        backend = _ConcreteMediaBackend(bus=bus)
        backend.bind_event_reporter(reporter)

        backend.load_track("file:///test.mp3")
        backend.play()
        backend.pause()
        backend.resume()
        backend.stop()
        backend.shutdown()

        self.assertEqual(bus.emitted, [])
        # the same lifecycle must still reach the daemon via report()
        self.assertGreater(reporter.call_count, 0)

    def test_standalone_construction_with_no_bus_argument_is_safe(self) -> None:
        """bus=None (the default) must not touch a real messagebus and
        must still support the full lifecycle without raising."""
        backend = _ConcreteMediaBackend()
        backend.load_track("file:///test.mp3")
        backend.play()
        backend.stop()  # no raise, no reporter bound either


# ---------------------------------------------------------------------------
# Family marker classes
# ---------------------------------------------------------------------------

class TestFamilyMarkers(unittest.TestCase):
    """AudioPlayerBackend/VideoPlayerBackend/WebPlayerBackend are thin markers."""

    def test_audio_player_backend_is_media_backend(self) -> None:
        self.assertTrue(issubclass(AudioPlayerBackend, MediaBackend))

    def test_video_player_backend_is_media_backend(self) -> None:
        self.assertTrue(issubclass(VideoPlayerBackend, MediaBackend))

    def test_web_player_backend_is_media_backend(self) -> None:
        self.assertTrue(issubclass(WebPlayerBackend, MediaBackend))

    def test_remote_audio_is_audio_backend_and_remote(self) -> None:
        self.assertTrue(issubclass(RemoteAudioPlayerBackend, AudioPlayerBackend))
        self.assertTrue(RemoteAudioPlayerBackend.is_remote)

    def test_remote_video_is_video_backend_and_remote(self) -> None:
        self.assertTrue(issubclass(RemoteVideoPlayerBackend, VideoPlayerBackend))
        self.assertTrue(RemoteVideoPlayerBackend.is_remote)

    def test_remote_web_is_web_backend_and_remote(self) -> None:
        self.assertTrue(issubclass(RemoteWebPlayerBackend, WebPlayerBackend))
        self.assertTrue(RemoteWebPlayerBackend.is_remote)

    def test_non_remote_defaults_false(self) -> None:
        self.assertFalse(AudioPlayerBackend.is_remote)
        self.assertFalse(VideoPlayerBackend.is_remote)
        self.assertFalse(WebPlayerBackend.is_remote)


if __name__ == "__main__":
    unittest.main()
