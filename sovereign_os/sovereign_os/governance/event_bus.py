"""Synchronous publish-subscribe hook system for governance events."""

from __future__ import annotations

import logging
from typing import Any, Callable

from .errors import GovernanceError
from .models import generate_id

logger = logging.getLogger("sovereign_os.governance.event_bus")

#: All event types the bus will accept for subscribe/publish.
KNOWN_EVENT_TYPES: frozenset[str] = frozenset(
    {
        "verdict.pass",
        "verdict.fail",
        "verdict.pause",
        "verdict.rollback",
        "verdict.redesign",
        "odr.breach",
        "intent.declared",
        "intent.fulfilled",
        "intent.expired",
        "intent.withdrawn",
    }
)

#: Handlers receive the event payload (a Verdict for ``verdict.*``/``odr.*``
#: events, an IntentDeclaration for ``intent.*`` events).
Handler = Callable[[Any], None]


class EventBus:
    """Publish-subscribe for governance events.

    Handlers run synchronously in subscription order. A handler that raises is
    caught and logged as a warning so it never blocks the remaining handlers.
    """

    def __init__(self) -> None:
        """Create an empty bus."""
        self._handlers: dict[str, dict[str, Handler]] = {}
        self._subscriptions: dict[str, str] = {}  # subscription_id -> event_type

    @staticmethod
    def _check_event_type(event_type: str) -> None:
        """Reject unknown event types so typos fail loudly instead of silently."""
        if event_type not in KNOWN_EVENT_TYPES:
            known = ", ".join(sorted(KNOWN_EVENT_TYPES))
            raise GovernanceError(f"unknown event type {event_type!r}; known types: {known}")

    def subscribe(self, event_type: str, handler: Handler) -> str:
        """Register a handler for ``event_type`` and return a subscription ID."""
        self._check_event_type(event_type)
        subscription_id = generate_id()
        self._handlers.setdefault(event_type, {})[subscription_id] = handler
        self._subscriptions[subscription_id] = event_type
        return subscription_id

    def unsubscribe(self, subscription_id: str) -> bool:
        """Remove a handler by subscription ID. Returns True if it existed."""
        event_type = self._subscriptions.pop(subscription_id, None)
        if event_type is None:
            return False
        self._handlers.get(event_type, {}).pop(subscription_id, None)
        return True

    def publish(self, event_type: str, payload: Any) -> int:
        """Fire all handlers for ``event_type`` with ``payload``.

        Returns the number of handlers invoked. Exceptions raised by handlers
        are caught and logged with a warning; they never propagate or block
        other handlers.
        """
        self._check_event_type(event_type)
        invoked = 0
        for subscription_id, handler in list(self._handlers.get(event_type, {}).items()):
            invoked += 1
            try:
                handler(payload)
            except Exception:
                logger.warning(
                    "handler %s for event %r raised; continuing with remaining handlers",
                    subscription_id,
                    event_type,
                    exc_info=True,
                )
        return invoked

    def list_subscriptions(self) -> dict[str, int]:
        """Return a mapping of event_type -> count of active handlers."""
        return {
            event_type: len(handlers)
            for event_type, handlers in self._handlers.items()
            if handlers
        }
