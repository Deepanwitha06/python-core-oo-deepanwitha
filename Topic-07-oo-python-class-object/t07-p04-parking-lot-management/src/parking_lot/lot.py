"""Stateful parking lot management with custom exceptions."""

from __future__ import annotations

from typing import ClassVar


class LotFullError(Exception):
    """Raised when attempting to park in a full parking lot."""


class InvalidTicketError(Exception):
    """Raised when leaving with an unknown or already closed ticket ID."""


class ParkingLot:
    """Manage parking tickets, slot availability, and hourly fee calculation."""

    HOURLY_RATE: ClassVar[int] = 30

    def __init__(self, capacity: int) -> None:
        """Initialize a parking lot with a positive slot capacity."""
        if isinstance(capacity, bool) or capacity <= 0:
            raise ValueError("Capacity must be a positive integer")
        self._capacity = capacity
        self._next_ticket_id = 1
        self._active_tickets: dict[int, str] = {}

    @property
    def available_slots(self) -> int:
        """Return the number of currently free parking slots."""
        return self._capacity - len(self._active_tickets)

    def park(self, plate: str) -> int:
        """Issue an incrementing ticket ID for a vehicle plate if a slot is free."""
        if not plate or not plate.strip():
            raise ValueError("License plate must not be empty")
        if self.available_slots == 0:
            raise LotFullError("No free slots")

        normalized_plate = plate.strip()
        if normalized_plate in self._active_tickets.values():
            raise ValueError(f"Vehicle {normalized_plate} is already parked")

        ticket_id = self._next_ticket_id
        self._next_ticket_id += 1
        self._active_tickets[ticket_id] = normalized_plate
        return ticket_id

    def leave(self, ticket_id: int, hours: float) -> float:
        """Close an active ticket, free its slot, and return the parking fee."""
        if ticket_id not in self._active_tickets:
            raise InvalidTicketError(f"Unknown ticket ID: {ticket_id}")
        if isinstance(hours, bool) or hours <= 0:
            raise ValueError("Hours must be positive")

        del self._active_tickets[ticket_id]
        return hours * self.HOURLY_RATE


def main() -> None:
    """Run the sample parking lot scenario."""
    lot = ParkingLot(2)
    print(lot.park("TN01AB1234"))
    print(lot.park("TN02CD5678"))
    try:
        print(lot.park("TN03EF9999"))
    except LotFullError as exc:
        print(f"LotFullError: {exc}")
    print(lot.leave(1, hours=3))
    print(lot.available_slots)


if __name__ == "__main__":
    main()
