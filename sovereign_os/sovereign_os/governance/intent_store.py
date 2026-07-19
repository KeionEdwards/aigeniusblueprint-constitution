"""Registry of declared intents — the governance layer's "goal board"."""

from __future__ import annotations

from typing import Callable

from ..exceptions import ParseError
from ..models import IntentRecord
from ..parser import parse_intent
from .errors import GovernanceError, IntentNotFoundError
from .models import (
    STATUS_ACTIVE,
    STATUS_EXPIRED,
    STATUS_FULFILLED,
    STATUS_WITHDRAWN,
    IntentDeclaration,
)


class IntentStore:
    """In-memory registry of intent declarations keyed by intent ID.

    Every declaration is parsed on entry, so downstream consumers can rely on
    the stored intent strings being well-formed and on cached
    :class:`IntentRecord` objects for matching.
    """

    def __init__(
        self, on_expire: Callable[[IntentDeclaration], None] | None = None
    ) -> None:
        """Create an empty store.

        ``on_expire`` is invoked once for each declaration the store marks
        EXPIRED during an active-list sweep (used by the engine to publish
        ``intent.expired`` events).
        """
        self._intents: dict[str, IntentDeclaration] = {}
        self._parsed: dict[str, IntentRecord] = {}
        self._on_expire = on_expire

    def declare(self, declaration: IntentDeclaration) -> IntentDeclaration:
        """Register a new intent, validating that its intent string parses.

        Raises :class:`GovernanceError` if the intent ID already exists or the
        intent string is malformed.
        """
        if declaration.intent_id in self._intents:
            raise GovernanceError(f"intent_id already exists: {declaration.intent_id!r}")
        try:
            record = parse_intent(declaration.intent_str)
        except ParseError as exc:
            raise GovernanceError(
                f"malformed intent string for {declaration.intent_id!r}: {exc}"
            ) from exc
        self._intents[declaration.intent_id] = declaration
        self._parsed[declaration.intent_id] = record
        return declaration

    def get(self, intent_id: str) -> IntentDeclaration:
        """Retrieve a declaration by ID. Raises :class:`IntentNotFoundError`."""
        try:
            return self._intents[intent_id]
        except KeyError:
            raise IntentNotFoundError(f"no intent with id: {intent_id!r}") from None

    def parsed_record(self, intent_id: str) -> IntentRecord:
        """Return the cached parsed :class:`IntentRecord` for an intent."""
        self.get(intent_id)  # raise IntentNotFoundError if missing
        return self._parsed[intent_id]

    def withdraw(self, intent_id: str) -> IntentDeclaration:
        """Mark an intent as WITHDRAWN and return the updated declaration."""
        declaration = self.get(intent_id)
        declaration.status = STATUS_WITHDRAWN
        return declaration

    def mark_fulfilled(self, intent_id: str) -> IntentDeclaration:
        """Mark an intent as FULFILLED and return the updated declaration."""
        declaration = self.get(intent_id)
        declaration.status = STATUS_FULFILLED
        return declaration

    def _sweep_expired(self) -> None:
        """Mark TTL-elapsed ACTIVE intents as EXPIRED, notifying ``on_expire``."""
        for declaration in self._intents.values():
            if declaration.status == STATUS_ACTIVE and declaration.is_expired():
                declaration.status = STATUS_EXPIRED
                if self._on_expire is not None:
                    self._on_expire(declaration)

    def list_active(self) -> list[IntentDeclaration]:
        """Return all ACTIVE intents, first marking any expired ones EXPIRED."""
        self._sweep_expired()
        return [d for d in self._intents.values() if d.status == STATUS_ACTIVE]

    def match_by_object(self, obj: str) -> list[IntentDeclaration]:
        """Find active intents whose parsed record targets ``obj``.

        Comparison is case-insensitive; used for auto-matching deltas.
        """
        target = obj.strip().upper()
        return [
            declaration
            for declaration in self.list_active()
            if self._parsed[declaration.intent_id].obj == target
        ]

    def all(self) -> dict[str, IntentDeclaration]:
        """Return a shallow copy of every stored declaration, keyed by ID."""
        return dict(self._intents)
