"""Base class for MediaProvider plugins.

A ``MediaProvider`` is a media *catalog/search* plugin — the in-process
replacement for the old OCP search skills (``OVOSCommonPlaybackSkill`` +
``@ocp_search``). The OCP pipeline loads providers and asks each one to search.

The one method that a provider must implement is ``search``::

    search(signals, lang="en-us", *, supported_playback_types=None,
           blocked_genres=None, region=None, session_id=None) -> list[Release]

``signals`` is the query (a :class:`mediavocab.Signals`); the keyword arguments
describe the request environment the pipeline knows about — a provider reads
whichever it cares about and ignores the rest. A provider that cannot serve the
query (wrong media, the device can't render it, a blocked genre, no network/API
key, …) just returns an empty list. Availability and routing are the provider's
own concern.

A provider with a fixed catalogue can also implement ``known_names(lang)``. The
names can tell a caller that "pon cadena ser" asks for a station, where "pon" is
also the verb of "pon la mesa" ("set the table").

Stream extraction is unchanged: a ``Release.uri`` may be a ``"{sei}//{uri}"``
deferred stream resolved at playback by the existing ``opm.ocp.extractor`` plugins.
"""
from __future__ import annotations

from abc import ABCMeta, abstractmethod
from typing import TYPE_CHECKING, ClassVar, List, Optional, Set

if TYPE_CHECKING:
    # mediavocab is an optional dependency: opm only needs it for type hints here.
    from mediavocab import Release, Signals


class MediaProvider(metaclass=ABCMeta):
    """A media catalog/search provider. Subclass and implement :meth:`search`.

    Args:
        config: instance configuration dict.
    """

    name: ClassVar[str] = ""
    """The name of the provider. Give it the same value as the entry point name:
    ``load_media_providers`` uses the entry point name as the key, and writes it here
    only when this is empty."""

    def __init__(self, config: Optional[dict] = None):
        self.config = config or {}

    @abstractmethod
    def search(self, signals: "Signals", lang: str = "en-us", *,
               supported_playback_types: Optional[Set[str]] = None,
               blocked_genres: Optional[Set[str]] = None,
               region: Optional[str] = None,
               session_id: Optional[str] = None) -> List["Release"]:
        """Return candidate playables for ``signals``.

        The only method a provider must implement.

        Args:
            signals: the query (:class:`mediavocab.Signals`).
            lang: BCP-47 language tag of the request.
            supported_playback_types: PlaybackType *values* the device can render
                (e.g. ``{"audio", "video"}``); ``None``/empty ⇒ no device gate.
            blocked_genres: genre tags the content policy blocks (e.g.
                ``{"adult"}``).
            region: ISO 3166-1 alpha-2 region of the request.
            session_id: originating session id.

        Returns zero or more :class:`~mediavocab.Release` candidates (each ranked
        by its own ``match_confidence``), or ``[]`` when this provider cannot
        serve the query.
        """

    def known_names(self, lang: str) -> List[str]:
        """Optional: the names in a fixed catalogue, such as stations or news feeds.

        The names are evidence that a request asks for media, so give full names
        only: "Radio Sol", never "Sol". The list can hold the same name more than one
        time, and it has no maximum length.

        This can be slow, because it may read a file or the network, and it may raise.
        A caller must call it outside a request and catch the error.

        Args:
            lang: BCP-47 language tag of the requests that can hold the names. A
                catalogue in one language can give the same names for all of them.

        Returns the names, or ``[]`` when the provider has none for ``lang`` or only
        knows its catalogue through :meth:`search`.
        """
        return []

    def shutdown(self) -> None:
        """Optional: release any resources the provider holds."""
