"""Data models for the governance layer.

These wrap the raw intent/delta strings of the core library with the identity,
timing, and audit metadata needed to run Sovereign OS as a live control system.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from ..models import AuditResult, Output

#: Intent lifecycle statuses.
STATUS_ACTIVE = "ACTIVE"
STATUS_FULFILLED = "FULFILLED"
STATUS_EXPIRED = "EXPIRED"
STATUS_WITHDRAWN = "WITHDRAWN"


def generate_id() -> str:
    """Return a short unique identifier (12 hex chars of a UUID4)."""
    return uuid.uuid4().hex[:12]


def utc_now() -> datetime:
    """Return the current timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


@dataclass
class IntentDeclaration:
    """What an agent submits when it declares an intent."""

    intent_id: str
    intent_str: str
    declared_at: datetime
    metadata: dict[str, Any] = field(default_factory=dict)
    ttl_seconds: int | None = None
    status: str = STATUS_ACTIVE

    @classmethod
    def create(
        cls,
        intent_str: str,
        *,
        metadata: dict[str, Any] | None = None,
        ttl_seconds: int | None = None,
    ) -> IntentDeclaration:
        """Build a declaration with a generated ID and current timestamp."""
        return cls(
            intent_id=generate_id(),
            intent_str=intent_str,
            declared_at=utc_now(),
            metadata=metadata or {},
            ttl_seconds=ttl_seconds,
        )

    def is_expired(self, now: datetime | None = None) -> bool:
        """Return True if this declaration's TTL has elapsed (never for None TTL)."""
        if self.ttl_seconds is None:
            return False
        reference = now if now is not None else utc_now()
        return (reference - self.declared_at).total_seconds() >= self.ttl_seconds


@dataclass
class DeltaReport:
    """What an external system submits when something happens."""

    report_id: str
    delta_str: str
    received_at: datetime
    source_system: str
    metadata: dict[str, Any] = field(default_factory=dict)
    target_intent_ids: list[str] | None = None

    @classmethod
    def create(
        cls,
        delta_str: str,
        *,
        source_system: str = "UNKNOWN",
        metadata: dict[str, Any] | None = None,
        target_intent_ids: list[str] | None = None,
    ) -> DeltaReport:
        """Build a report with a generated ID and current timestamp."""
        return cls(
            report_id=generate_id(),
            delta_str=delta_str,
            received_at=utc_now(),
            source_system=source_system,
            metadata=metadata or {},
            target_intent_ids=target_intent_ids,
        )


@dataclass
class Verdict:
    """The governance engine's decision after evaluating a delta against an intent."""

    intent_id: str
    report_id: str
    output: Output
    audit_result: AuditResult
    context_snapshot: dict[str, Any]
    issued_at: datetime
    recommendations: list[str] = field(default_factory=list)


@dataclass
class GovernanceState:
    """Serializable snapshot of the entire governance engine state."""

    intents: dict[str, IntentDeclaration]
    contexts: dict[str, dict[str, Any]]
    audit_log: list[Verdict]
    created_at: datetime
    last_updated: datetime
    version: str = "1.2"
