"""Unit tests for the EventBus."""

from __future__ import annotations

import logging

import pytest

from sovereign_os.governance import EventBus, GovernanceError


def test_subscribe_and_publish() -> None:
    bus = EventBus()
    received: list[object] = []
    bus.subscribe("verdict.pass", received.append)
    count = bus.publish("verdict.pass", "payload")
    assert count == 1
    assert received == ["payload"]


def test_publish_only_fires_matching_type() -> None:
    bus = EventBus()
    received: list[object] = []
    bus.subscribe("verdict.pass", received.append)
    assert bus.publish("verdict.fail", "x") == 0
    assert received == []


def test_unsubscribe() -> None:
    bus = EventBus()
    received: list[object] = []
    sub_id = bus.subscribe("verdict.pass", received.append)
    assert bus.unsubscribe(sub_id) is True
    assert bus.unsubscribe(sub_id) is False
    bus.publish("verdict.pass", "x")
    assert received == []


def test_handler_exception_does_not_block_others(caplog: pytest.LogCaptureFixture) -> None:
    bus = EventBus()
    received: list[object] = []

    def broken(_payload: object) -> None:
        raise RuntimeError("boom")

    bus.subscribe("verdict.fail", broken)
    bus.subscribe("verdict.fail", received.append)
    with caplog.at_level(logging.WARNING, logger="sovereign_os.governance.event_bus"):
        count = bus.publish("verdict.fail", "payload")
    assert count == 2
    assert received == ["payload"]
    assert any("raised" in record.message for record in caplog.records)


def test_list_subscriptions() -> None:
    bus = EventBus()
    bus.subscribe("verdict.pass", lambda _: None)
    bus.subscribe("verdict.pass", lambda _: None)
    bus.subscribe("odr.breach", lambda _: None)
    assert bus.list_subscriptions() == {"verdict.pass": 2, "odr.breach": 1}


def test_unknown_event_type_rejected() -> None:
    bus = EventBus()
    with pytest.raises(GovernanceError, match="unknown event type"):
        bus.subscribe("verdict.typo", lambda _: None)
    with pytest.raises(GovernanceError, match="unknown event type"):
        bus.publish("verdict.typo", "x")
