"""Serialization, restoration, forking, and diffing of CAL contexts.

The core :class:`~sovereign_os.models.Context` has no record-ID field and core
modules must not be modified, so the governance layer tracks identity through
:class:`TrackedContext`, a drop-in subclass that adds ``record_id``.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from ..models import Context, State
from .errors import ContextRestoreError


@dataclass
class TrackedContext(Context):
    """A core Context extended with a governance-layer record identifier."""

    record_id: str | None = None


class ContextManager:
    """Serialize, restore, fork, and diff :class:`Context` objects."""

    REQUIRED_FIELDS: tuple[str, ...] = (
        "state",
        "fc1_flag",
        "odr_window_size",
        "odr_min_hits",
        "audit_history",
    )

    def serialize(self, ctx: Context) -> dict[str, Any]:
        """Convert a Context to a JSON-serializable dict.

        Audit history entries are emitted as ``{"passed": bool}`` dicts. The
        ``record_id`` key is None for plain core contexts.
        """
        return {
            "state": ctx.state.value,
            "fc1_flag": ctx.fc1_flag,
            "odr_window_size": ctx.odr_window_size,
            "odr_min_hits": ctx.odr_min_hits,
            "audit_history": [{"passed": bool(passed)} for passed in ctx.audit_history],
            "rollback_anchor": ctx.rollback_anchor,
            "record_id": getattr(ctx, "record_id", None),
        }

    def restore(self, data: dict[str, Any]) -> TrackedContext:
        """Reconstruct a context from a serialized dict.

        Raises :class:`ContextRestoreError` on missing or invalid fields.
        Accepts audit history entries as either raw booleans or
        ``{"passed": bool}`` dicts.
        """
        missing = [name for name in self.REQUIRED_FIELDS if name not in data]
        if missing:
            raise ContextRestoreError(f"serialized context missing fields: {', '.join(missing)}")
        try:
            state = State(data["state"])
        except ValueError:
            raise ContextRestoreError(f"invalid state value: {data['state']!r}") from None
        history_raw = data["audit_history"]
        if not isinstance(history_raw, list):
            raise ContextRestoreError(f"audit_history must be a list, got: {type(history_raw).__name__}")
        history: list[bool] = []
        for entry in history_raw:
            if isinstance(entry, bool):
                history.append(entry)
            elif isinstance(entry, dict) and isinstance(entry.get("passed"), bool):
                history.append(entry["passed"])
            else:
                raise ContextRestoreError(f"invalid audit_history entry: {entry!r}")
        try:
            window_size = int(data["odr_window_size"])
            min_hits = int(data["odr_min_hits"])
        except (TypeError, ValueError):
            raise ContextRestoreError("odr_window_size and odr_min_hits must be integers") from None
        return TrackedContext(
            state=state,
            fc1_flag=bool(data["fc1_flag"]),
            odr_window_size=window_size,
            odr_min_hits=min_hits,
            audit_history=history,
            rollback_anchor=data.get("rollback_anchor"),
            record_id=data.get("record_id"),
        )

    def fork(self, ctx: Context, new_record_id: str) -> TrackedContext:
        """Create an independent deep copy of ``ctx`` under a new record ID.

        Used for what-if analysis: the fork can be mutated freely without
        affecting the original context.
        """
        forked = self.restore(self.serialize(ctx))
        forked.record_id = new_record_id
        return forked

    def diff(self, before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
        """Compare two serialized contexts and describe what changed.

        Returns a dict with keys:

        - ``state_changed``: None, or ``{"from": ..., "to": ...}``
        - ``new_audits``: audit entries appended since ``before`` (the whole
          ``after`` history if the rolling window rotated)
        - ``odr_status``: ``{"hits", "window_full", "breached"}`` for ``after``
        - ``flags_changed``: changed values for ``fc1_flag`` / ``rollback_anchor``
        """
        state_changed: dict[str, Any] | None = None
        if before["state"] != after["state"]:
            state_changed = {"from": before["state"], "to": after["state"]}

        before_history = before["audit_history"]
        after_history = after["audit_history"]
        if after_history[: len(before_history)] == before_history:
            new_audits = after_history[len(before_history):]
        else:
            new_audits = list(after_history)

        hits = sum(1 for entry in after_history if entry["passed"])
        window_full = len(after_history) >= after["odr_window_size"]
        odr_status = {
            "hits": hits,
            "window_full": window_full,
            "breached": window_full and hits < after["odr_min_hits"],
        }

        flags_changed: dict[str, Any] = {}
        for flag in ("fc1_flag", "rollback_anchor"):
            if before.get(flag) != after.get(flag):
                flags_changed[flag] = {"from": before.get(flag), "to": after.get(flag)}

        return {
            "state_changed": state_changed,
            "new_audits": new_audits,
            "odr_status": odr_status,
            "flags_changed": flags_changed,
        }
