"""Unit tests for role-contamination detection."""

from __future__ import annotations

from sovereign_os import detect_contamination, parse_delta


def test_commentary_object_is_contaminated() -> None:
    delta = parse_delta("D: DOER: ACK(COMMENTARY:STATUS_UPDATE, VAL:ENUM{DONE})")
    assert detect_contamination(delta) is True


def test_text_value_type_is_contaminated() -> None:
    delta = parse_delta("D: DOER: NOTE(REPORT:SUMMARY, VAL:TEXT{went great boss})")
    assert detect_contamination(delta) is True


def test_clean_delta_not_contaminated() -> None:
    delta = parse_delta("D: REGISTRY: SET(STATUS:CASE-1, VAL:ENUM{APPROVED})?EVID:REF{DOC-1}")
    assert detect_contamination(delta) is False


def test_mixed_delta_is_contaminated() -> None:
    delta = parse_delta(
        "D: DOER: SET(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})?EVID:REF{GRANT-77}; "
        "ACK(COMMENTARY:MOOD, VAL:TEXT{all good, went great})"
    )
    assert detect_contamination(delta) is True


def test_empty_delta_not_contaminated() -> None:
    delta = parse_delta("D: DOER:")
    assert detect_contamination(delta) is False
