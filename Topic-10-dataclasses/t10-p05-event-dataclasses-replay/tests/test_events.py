"""Tests for event-sourced account dataclasses and replay."""

import json
from dataclasses import FrozenInstanceError

import pytest

from event_sourcing.events import (
    AccountEvent,
    Deposited,
    UnknownEventError,
    Withdrawn,
    from_dict,
    replay,
    to_dict,
)


def test_sample_replay_and_serialization() -> None:
    events: list[AccountEvent] = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]
    assert replay(events) == 300
    assert [to_dict(e) for e in events] == [
        {"type": "Deposited", "account_id": "A1", "amount": 500},
        {"type": "Withdrawn", "account_id": "A1", "amount": 200},
    ]


def test_json_round_trip_and_replay() -> None:
    events: list[AccountEvent] = [
        Deposited(account_id="A1", amount=1000),
        Withdrawn(account_id="A1", amount=350),
        Deposited(account_id="A1", amount=150),
    ]
    raw_json = json.dumps([to_dict(e) for e in events])
    rebuilt = [from_dict(item) for item in json.loads(raw_json)]
    assert rebuilt == events
    assert replay(rebuilt) == 800


def test_unknown_event_raises_unknown_event_error() -> None:
    with pytest.raises(UnknownEventError):
        from_dict({"type": "Closed", "account_id": "A1"})
    with pytest.raises(UnknownEventError):
        from_dict({"account_id": "A1", "amount": 100})

    class FakeEvent:
        pass

    with pytest.raises(UnknownEventError):
        to_dict(FakeEvent())  # type: ignore[arg-type]
    with pytest.raises(UnknownEventError):
        replay([FakeEvent()])  # type: ignore[list-item]


def test_events_are_frozen() -> None:
    event = Deposited(account_id="A1", amount=500)
    with pytest.raises(FrozenInstanceError):
        event.amount = 999  # type: ignore[misc]


def test_events_use_slots() -> None:
    event = Withdrawn(account_id="A1", amount=200)
    assert not hasattr(event, "__dict__")
    with pytest.raises(AttributeError):
        event.extra = "nope"  # type: ignore[attr-defined]


def test_events_are_keyword_only() -> None:
    with pytest.raises(TypeError):
        Deposited("A1", 500)  # type: ignore[misc]
    with pytest.raises(TypeError):
        Withdrawn("A1", 200)  # type: ignore[misc]


def test_event_validation_and_empty_replay() -> None:
    assert replay([]) == 0
    with pytest.raises(ValueError):
        Deposited(account_id=" ", amount=100)
    with pytest.raises(ValueError):
        Withdrawn(account_id="A1", amount=0)
    with pytest.raises(ValueError):
        Deposited(account_id="A1", amount=True)
