"""Exception types for Sovereign OS."""

from __future__ import annotations


class SovereignError(Exception):
    """Base class for all Sovereign OS errors."""


class ParseError(SovereignError):
    """Raised when an intent or delta string cannot be parsed."""


class ValidationError(SovereignError):
    """Raised when a parsed record fails semantic validation."""
