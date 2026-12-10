"""Tests for vehicle rental pricing."""

import pytest

from vehicle_rental.rental import Bike, Car, Vehicle


def test_sample_car_and_bike_rental_costs() -> None:
    assert Car("Swift").rent_cost(3) == 6900
    assert Bike("Splendor").rent_cost(3) == 1500


def test_inheritance_relationships() -> None:
    car = Car("Swift")
    bike = Bike("Splendor")
    assert isinstance(car, Vehicle)
    assert isinstance(bike, Vehicle)


def test_custom_rates_and_single_day_rental() -> None:
    vehicle = Vehicle("Van", 3000)
    assert vehicle.rent_cost(1) == 3000
    assert Car("Sedan", daily_rate=2500, insurance_per_day=400).rent_cost(2) == 5800
    assert Bike("Scooter", daily_rate=600).rent_cost(2) == 1200


def test_rejects_invalid_days() -> None:
    car = Car("Swift")
    with pytest.raises(ValueError):
        car.rent_cost(0)
    with pytest.raises(ValueError):
        car.rent_cost(-2)


def test_rejects_invalid_vehicle_initialization() -> None:
    with pytest.raises(ValueError):
        Vehicle("", 1000)
    with pytest.raises(ValueError):
        Vehicle("Van", 0)
    with pytest.raises(ValueError):
        Car("Swift", insurance_per_day=-50)
