"""Evidence requirement rules.

Predicates in :data:`EVIDENCE_REQUIRED` must carry at least one evidence token
to be trusted. ``SUBMIT`` is stricter: it requires at least one ``EVID:REF{...}``
token specifically.
"""

from __future__ import annotations

from .models import DeltaEvent

#: Predicates whose events must carry evidence to count as verified.
EVIDENCE_REQUIRED: frozenset[str] = frozenset(
    {"SET", "GAIN", "LOSE", "VERIFY", "RECEIVE", "PAY", "SUBMIT"}
)

#: Evidence kind that ``SUBMIT`` events specifically require.
SUBMIT_REQUIRED_KIND = "REF"


def requires_evidence(predicate: str) -> bool:
    """Return True if events with this predicate must carry evidence."""
    return predicate.strip().upper() in EVIDENCE_REQUIRED


def has_required_evidence(event: DeltaEvent) -> bool:
    """Return True if ``event`` satisfies its predicate's evidence rules.

    Events whose predicate is not in :data:`EVIDENCE_REQUIRED` pass regardless
    of attached evidence. ``SUBMIT`` events need an ``EVID:REF{...}`` token;
    all other requiring predicates accept any ``EVID:*`` token.
    """
    predicate = event.predicate.strip().upper()
    if predicate not in EVIDENCE_REQUIRED:
        return True
    if predicate == "SUBMIT":
        return any(token.kind.upper() == SUBMIT_REQUIRED_KIND for token in event.evidence)
    return len(event.evidence) > 0
