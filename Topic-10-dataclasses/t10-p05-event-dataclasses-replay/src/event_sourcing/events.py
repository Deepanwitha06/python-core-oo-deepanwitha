"""Event-sourced account model with frozen, slotted, kw-only dataclasses."""

from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass
from typing import Any, TypeAlias


class UnknownEventError(Exception):
    """Raised when serializing, deserializing, or replaying an unknown event."""


def _validate_event(account_id: str, amount: int) -> None:
    """Validate common account event fields."""
    if not account_id or not account_id.strip():
        raise ValueError("account_id must not be empty")
    if isinstance(amount, bool) or not isinstance(amount, int) or amount <= 0:
        raise ValueError("amount must be a positive integer")


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    """Immutable deposit event."""

    account_id: str
    amount: int

    def __post_init__(self) -> None:
        """Validate deposit event fields."""
        _validate_event(self.account_id, self.amount)


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    """Immutable withdrawal event."""

    account_id: str
    amount: int

    def __post_init__(self) -> None:
        """Validate withdrawal event fields."""
        _validate_event(self.account_id, self.amount)


AccountEvent: TypeAlias = Deposited | Withdrawn

_EVENT_REGISTRY: dict[str, type[Deposited | Withdrawn]] = {
    Deposited.__name__: Deposited,
    Withdrawn.__name__: Withdrawn,
}


def to_dict(event: AccountEvent) -> dict[str, Any]:
    """Serialize a typed account event into a tagged dictionary."""
    event_type = type(event).__name__
    if event_type not in _EVENT_REGISTRY or not isinstance(
        event, (Deposited, Withdrawn)
    ):
        raise UnknownEventError(f"Unknown event type: {event_type!r}")
    return {"type": event_type, **asdict(event)}


def from_dict(data: Mapping[str, Any]) -> AccountEvent:
    """Deserialize a tagged dictionary back into a typed event via registry."""
    event_type = data.get("type")
    if not isinstance(event_type, str) or event_type not in _EVENT_REGISTRY:
        raise UnknownEventError(f"Unknown event type: {event_type!r}")
    event_cls = _EVENT_REGISTRY[event_type]
    payload = {key: value for key, value in data.items() if key != "type"}
    return event_cls(**payload)


def replay(events: Iterable[AccountEvent]) -> int:
    """Derive the current account balance by replaying an event sequence."""
    balance = 0
    for event in events:
        if isinstance(event, Deposited):
            balance += event.amount
        elif isinstance(event, Withdrawn):
            balance -= event.amount
        else:
            raise UnknownEventError(f"Unknown event type: {type(event).__name__!r}")
    return balance


def main() -> None:
    """Run the sample event-sourced account replay scenario."""
    events: list[AccountEvent] = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]
    print(replay(events))
    print([to_dict(event) for event in events])


if __name__ == "__main__":
    main()
