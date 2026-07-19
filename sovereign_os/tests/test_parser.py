"""Unit tests for the intent and delta parsers."""

from __future__ import annotations

import pytest

from sovereign_os import (
    DEFAULT_PRIORITY,
    Layer,
    ParseError,
    parse_delta,
    parse_intent,
    parse_value_token,
    split_by_comma_respecting_braces,
)


class TestParseIntent:
    def test_all_optional_fields(self) -> None:
        record = parse_intent(
            "I: OPERATOR->SET(STATUS:CASE-100, VAL:ENUM{APPROVED})@ADMIN!1#CASEWORK,URGENT"
        )
        assert record.actor == "OPERATOR"
        assert record.predicate == "SET"
        assert record.obj == "STATUS:CASE-100"
        assert record.value_type == "ENUM"
        assert record.value == "APPROVED"
        assert record.layer is Layer.ADMIN
        assert record.priority == 1
        assert record.tags == ["CASEWORK", "URGENT"]

    def test_no_optional_fields_uses_defaults(self) -> None:
        record = parse_intent("I: OPERATOR->GAIN(PERMISSION:ACCESS_X, VAL:BOOL{TRUE})")
        assert record.layer is Layer.UNSPECIFIED
        assert record.priority == DEFAULT_PRIORITY
        assert record.tags == []

    def test_only_layer(self) -> None:
        record = parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK})@LEGAL")
        assert record.layer is Layer.LEGAL
        assert record.priority == DEFAULT_PRIORITY
        assert record.tags == []

    def test_only_priority(self) -> None:
        record = parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK})!7")
        assert record.layer is Layer.UNSPECIFIED
        assert record.priority == 7
        assert record.tags == []

    def test_only_tags(self) -> None:
        record = parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK})#ALPHA,BETA")
        assert record.layer is Layer.UNSPECIFIED
        assert record.priority == DEFAULT_PRIORITY
        assert record.tags == ["ALPHA", "BETA"]

    def test_priority_and_layer_reversed_order(self) -> None:
        record = parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK})!2@FINANCIAL#T1")
        assert record.layer is Layer.FINANCIAL
        assert record.priority == 2
        assert record.tags == ["T1"]

    def test_whitespace_variations(self) -> None:
        record = parse_intent("  I:  OPERATOR -> SET( STATUS:X , VAL:ENUM{OK} ) @ ADMIN ! 2  ")
        assert record.actor == "OPERATOR"
        assert record.obj == "STATUS:X"
        assert record.layer is Layer.ADMIN
        assert record.priority == 2

    def test_missing_prefix_raises(self) -> None:
        with pytest.raises(ParseError, match="must start with 'I:'"):
            parse_intent("OPERATOR->SET(STATUS:X, VAL:ENUM{OK})")

    def test_missing_arrow_raises(self) -> None:
        with pytest.raises(ParseError, match="->"):
            parse_intent("I: SET(STATUS:X, VAL:ENUM{OK})")

    def test_missing_closing_brace_raises(self) -> None:
        with pytest.raises(ParseError):
            parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK)")

    def test_unknown_layer_raises(self) -> None:
        with pytest.raises(ParseError, match="unknown layer"):
            parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK})@MOON")

    def test_non_integer_priority_raises(self) -> None:
        with pytest.raises(ParseError, match="priority"):
            parse_intent("I: A->SET(STATUS:X, VAL:ENUM{OK})!HIGH")

    def test_wrong_argument_count_raises(self) -> None:
        with pytest.raises(ParseError, match="2 arguments"):
            parse_intent("I: A->SET(STATUS:X)")


class TestParseDelta:
    def test_multiple_events_with_evidence(self) -> None:
        record = parse_delta(
            "D: REGISTRY: SET(STATUS:CASE-100, VAL:ENUM{APPROVED})?EVID:REF{DOC-1}"
            "?EVID:HASH{ABC123}; ACK(RECEIPT:CASE-100, VAL:ENUM{RECEIVED})?EVID:REF{RCPT-1}"
        )
        assert record.source == "REGISTRY"
        assert len(record.events) == 2
        first, second = record.events
        assert first.predicate == "SET"
        assert [(t.kind, t.ref) for t in first.evidence] == [
            ("REF", "DOC-1"),
            ("HASH", "ABC123"),
        ]
        assert second.predicate == "ACK"
        assert second.obj == "RECEIPT:CASE-100"

    def test_single_event_no_evidence(self) -> None:
        record = parse_delta("D: CLERK: ACK(NOTE:X, VAL:ENUM{OK})")
        assert record.source == "CLERK"
        assert len(record.events) == 1
        assert record.events[0].evidence == []

    def test_trailing_semicolon_skipped(self) -> None:
        record = parse_delta("D: CLERK: ACK(NOTE:X, VAL:ENUM{OK});")
        assert len(record.events) == 1

    def test_empty_event_list(self) -> None:
        record = parse_delta("D: CLERK:")
        assert record.source == "CLERK"
        assert record.events == []

    def test_comma_inside_braces_not_split(self) -> None:
        record = parse_delta("D: DOER: ACK(RECEIPT:X, VAL:ENUM{DONE, REALLY})")
        assert record.events[0].value == "DONE, REALLY"

    def test_missing_prefix_raises(self) -> None:
        with pytest.raises(ParseError, match="must start with 'D:'"):
            parse_delta("REGISTRY: SET(STATUS:X, VAL:ENUM{OK})")

    def test_missing_source_raises(self) -> None:
        with pytest.raises(ParseError):
            parse_delta("D: SET(STATUS:X, VAL:ENUM{OK})")

    def test_malformed_evidence_raises(self) -> None:
        with pytest.raises(ParseError, match="EVID"):
            parse_delta("D: SRC: SET(STATUS:X, VAL:ENUM{OK})?PROOF{Y}")

    def test_missing_closing_paren_raises(self) -> None:
        with pytest.raises(ParseError, match="closing"):
            parse_delta("D: SRC: SET(STATUS:X, VAL:ENUM{OK}")


class TestHelpers:
    def test_split_by_comma_respecting_braces(self) -> None:
        assert split_by_comma_respecting_braces("A, VAL:ENUM{X, Y}, B") == [
            "A",
            " VAL:ENUM{X, Y}",
            " B",
        ]

    def test_parse_value_token(self) -> None:
        assert parse_value_token("VAL:BOOL{TRUE}") == ("BOOL", "TRUE")

    def test_parse_value_token_missing_brace_raises(self) -> None:
        with pytest.raises(ParseError):
            parse_value_token("VAL:BOOL")

    def test_unbalanced_braces_raise(self) -> None:
        with pytest.raises(ParseError, match="unbalanced"):
            split_by_comma_respecting_braces("A{B, C")

    def test_unbalanced_closing_brace_raises(self) -> None:
        with pytest.raises(ParseError, match="unbalanced"):
            split_by_comma_respecting_braces("A}B")

    def test_value_token_not_ending_with_brace_raises(self) -> None:
        with pytest.raises(ParseError, match="closing"):
            parse_value_token("VAL:ENUM{OK}X")

    def test_whitespace_only_predicate_raises(self) -> None:
        with pytest.raises(ParseError):
            parse_intent("I: A->  (STATUS:X, VAL:ENUM{OK})")

    def test_evidence_not_ending_with_brace_raises(self) -> None:
        with pytest.raises(ParseError, match="closing"):
            parse_delta("D: SRC: SET(STATUS:X, VAL:ENUM{OK})?EVID:REF{R}X")


class TestMalformedInputs:
    @pytest.mark.parametrize(
        "intent",
        [
            "I: ->SET(STATUS:X, VAL:ENUM{OK})",  # empty actor
            "I: A->(STATUS:X, VAL:ENUM{OK})",  # missing predicate
            "I: A->SET STATUS",  # no call parentheses
            "I: A->SET(, VAL:ENUM{OK})",  # empty object
            "I: A->SET(STATUS:X, ENUM{OK})",  # value token missing VAL: prefix
            "I: A->SET(STATUS:X, VAL:{OK})",  # value token missing type
            "I: A->SET(STATUS:X, VAL:ENUM{OK})@",  # empty layer segment
            "I: A->SET(STATUS:X, VAL:ENUM{OK}) EXTRA",  # trailing junk
        ],
    )
    def test_malformed_intents_raise(self, intent: str) -> None:
        with pytest.raises(ParseError):
            parse_intent(intent)

    @pytest.mark.parametrize(
        "delta",
        [
            "D: SRC",  # no source delimiter
            "D: : SET(STATUS:X, VAL:ENUM{OK})",  # empty source
            "D: SRC: SET(STATUS:X, VAL:ENUM{OK}) EXTRA",  # junk after event
            "D: SRC: SET(STATUS:X, VAL:ENUM{OK})?EVID:REF",  # evidence missing braces
            "D: SRC: SET(STATUS:X, VAL:ENUM{OK})?EVID:{R}",  # evidence missing kind
            "D: SRC: SET(STATUS:X, VAL:ENUM{OK})?EVID:REF{R",  # unclosed evidence brace
        ],
    )
    def test_malformed_deltas_raise(self, delta: str) -> None:
        with pytest.raises(ParseError):
            parse_delta(delta)
