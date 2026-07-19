"""Unit tests for evidence requirement rules."""

from __future__ import annotations

from sovereign_os import DeltaEvent, EvidenceToken, has_required_evidence, requires_evidence


def _event(predicate: str, evidence: list[EvidenceToken] | None = None) -> DeltaEvent:
    return DeltaEvent(
        predicate=predicate,
        obj="STATUS:CASE-1",
        value_type="ENUM",
        value="APPROVED",
        evidence=evidence or [],
    )


def test_submit_with_ref_evidence_passes() -> None:
    event = _event("SUBMIT", [EvidenceToken(kind="REF", ref="DOC-1")])
    assert has_required_evidence(event) is True


def test_submit_without_ref_but_other_evidence_fails() -> None:
    event = _event("SUBMIT", [EvidenceToken(kind="HASH", ref="ABC123")])
    assert has_required_evidence(event) is False


def test_submit_with_no_evidence_fails() -> None:
    assert has_required_evidence(_event("SUBMIT")) is False


def test_set_with_any_evidence_passes() -> None:
    event = _event("SET", [EvidenceToken(kind="HASH", ref="ABC123")])
    assert has_required_evidence(event) is True


def test_set_with_no_evidence_fails() -> None:
    assert has_required_evidence(_event("SET")) is False


def test_non_required_predicate_passes_regardless() -> None:
    assert has_required_evidence(_event("ACK")) is True
    assert has_required_evidence(_event("ACK", [EvidenceToken(kind="REF", ref="R")])) is True


def test_requires_evidence_membership() -> None:
    for predicate in ("SET", "GAIN", "LOSE", "VERIFY", "RECEIVE", "PAY", "SUBMIT"):
        assert requires_evidence(predicate) is True
    assert requires_evidence("ACK") is False
