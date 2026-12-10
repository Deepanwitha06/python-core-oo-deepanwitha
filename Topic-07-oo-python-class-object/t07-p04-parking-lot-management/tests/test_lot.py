"""Tests for parking lot management."""

import pytest

from parking_lot.lot import InvalidTicketError, LotFullError, ParkingLot


def test_sample_parking_flow() -> None:
    lot = ParkingLot(2)
    assert lot.available_slots == 2
    assert lot.park("TN01AB1234") == 1
    assert lot.park("TN02CD5678") == 2
    assert lot.available_slots == 0

    with pytest.raises(LotFullError, match="No free slots"):
        lot.park("TN03EF9999")

    assert lot.leave(1, hours=3) == 90
    assert lot.available_slots == 1


def test_ticket_ids_continue_increasing_after_leave() -> None:
    lot = ParkingLot(2)
    t1 = lot.park("KA01AA1111")
    t2 = lot.park("KA01BB2222")
    assert (t1, t2) == (1, 2)

    lot.leave(t1, hours=1)
    t3 = lot.park("KA01CC3333")
    assert t3 == 3
    assert lot.available_slots == 0


def test_unknown_and_already_closed_ticket_raise_invalid_ticket_error() -> None:
    lot = ParkingLot(1)
    t1 = lot.park("TN01AB1234")
    with pytest.raises(InvalidTicketError):
        lot.leave(999, hours=2)

    assert lot.leave(t1, hours=2) == 60
    with pytest.raises(InvalidTicketError):
        lot.leave(t1, hours=1)


def test_available_slots_is_read_only_and_invalid_hours_keep_ticket() -> None:
    lot = ParkingLot(1)
    t1 = lot.park("TN01AB1234")

    with pytest.raises(AttributeError):
        lot.available_slots = 5  # type: ignore[misc]

    with pytest.raises(ValueError):
        lot.leave(t1, hours=0)
    assert lot.available_slots == 0


def test_rejects_invalid_capacity_empty_plate_and_duplicate_plate() -> None:
    with pytest.raises(ValueError):
        ParkingLot(0)
    with pytest.raises(ValueError):
        ParkingLot(-3)

    lot = ParkingLot(2)
    with pytest.raises(ValueError):
        lot.park("   ")

    lot.park("TN01AB1234")
    with pytest.raises(ValueError):
        lot.park("TN01AB1234")


def test_fractional_hours_and_reuse_after_leave() -> None:
    lot = ParkingLot(1)
    t1 = lot.park("MH01XY0001")
    assert lot.leave(t1, hours=1.5) == 45.0
    t2 = lot.park("MH01XY0001")
    assert t2 == 2
    assert lot.available_slots == 0
