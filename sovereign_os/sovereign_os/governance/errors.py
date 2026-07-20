"""Governance-layer exceptions."""

from __future__ import annotations

from ..exceptions import SovereignError


class GovernanceError(SovereignError):
    """Base class for governance-layer errors (bad declarations, routing, events)."""


class IntentNotFoundError(GovernanceError):
    """Raised when an intent ID is not present in the intent store."""


class ContextRestoreError(GovernanceError):
    """Raised when a serialized context cannot be reconstructed."""
