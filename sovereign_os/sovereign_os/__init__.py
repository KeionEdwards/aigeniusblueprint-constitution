"""Sovereign OS v1.2 - deterministic intent/delta audit framework.

Public API::

    from sovereign_os import CAL_decide, Context, Output

    ctx = Context.create_default()
    output, result = CAL_decide(intent_str, delta_str, ctx)
"""

from __future__ import annotations

from .cal import CAL_decide, run_audit
from .contamination import detect_contamination, event_is_contaminated
from .evidence import EVIDENCE_REQUIRED, has_required_evidence, requires_evidence
from .exceptions import ParseError, SovereignError, ValidationError
from .models import (
    DEFAULT_PRIORITY,
    RC_COERENT_PASS,
    RC_COHERENT_PASS,
    RC_DELTA_MISMATCH,
    RC_FC1_LAYER_COLLAPSE,
    RC_NO_DELTA,
    RC_ODR_BREACH,
    RC_ROLE_CONTAMINATION,
    RC_UNVERIFIABLE_SUCCESS_SIGNAL,
    AuditResult,
    Context,
    DeltaEvent,
    DeltaRecord,
    EvidenceToken,
    IntentRecord,
    Layer,
    Output,
    State,
)
from .odr import update_odr_and_check
from .parser import (
    parse_delta,
    parse_intent,
    parse_value_token,
    split_by_comma_respecting_braces,
)
from .predicates import event_satisfies_intent, predicate_equivalents, value_equivalence

__version__ = "1.2.0"

__all__ = [
    "__version__",
    # cal
    "CAL_decide",
    "run_audit",
    # models
    "Layer",
    "State",
    "Output",
    "EvidenceToken",
    "IntentRecord",
    "DeltaEvent",
    "DeltaRecord",
    "AuditResult",
    "Context",
    "DEFAULT_PRIORITY",
    # reason codes
    "RC_COERENT_PASS",
    "RC_COHERENT_PASS",
    "RC_ROLE_CONTAMINATION",
    "RC_FC1_LAYER_COLLAPSE",
    "RC_ODR_BREACH",
    "RC_DELTA_MISMATCH",
    "RC_NO_DELTA",
    "RC_UNVERIFIABLE_SUCCESS_SIGNAL",
    # parser
    "parse_intent",
    "parse_delta",
    "parse_value_token",
    "split_by_comma_respecting_braces",
    # evidence
    "EVIDENCE_REQUIRED",
    "requires_evidence",
    "has_required_evidence",
    # predicates
    "predicate_equivalents",
    "value_equivalence",
    "event_satisfies_intent",
    # contamination
    "detect_contamination",
    "event_is_contaminated",
    # odr
    "update_odr_and_check",
    # exceptions
    "SovereignError",
    "ParseError",
    "ValidationError",
]
