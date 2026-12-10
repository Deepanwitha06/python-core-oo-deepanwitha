"""Tests for payroll classes."""

import pytest

from payroll_system.payroll import Employee, Engineer, Manager


def test_sample_engineer_and_manager_monthly_pay() -> None:
    assert Engineer("Asha", 80000, bonus_pct=10).monthly_pay() == 88000.0
    assert Manager("Ravi", 100000, team_size=5).monthly_pay() == 110000


def test_base_employee_and_zero_modifiers() -> None:
    assert Employee("Meena", 50000).monthly_pay() == 50000
    assert Engineer("Kiran", 70000).monthly_pay() == 70000.0
    assert Manager("Divya", 90000).monthly_pay() == 90000


def test_inheritance_relationships() -> None:
    eng = Engineer("Asha", 80000, bonus_pct=10)
    mgr = Manager("Ravi", 100000, team_size=5)
    assert isinstance(eng, Employee)
    assert isinstance(mgr, Employee)


def test_polymorphic_payroll_sum() -> None:
    staff: list[Employee] = [
        Employee("Meena", 50000),
        Engineer("Asha", 80000, bonus_pct=10),
        Manager("Ravi", 100000, team_size=5),
    ]
    assert sum(member.monthly_pay() for member in staff) == 248000.0


def test_rejects_invalid_base_employee_inputs() -> None:
    with pytest.raises(ValueError):
        Employee("", 50000)
    with pytest.raises(ValueError):
        Employee("Meena", -1)


def test_rejects_invalid_subclass_modifiers() -> None:
    with pytest.raises(ValueError):
        Engineer("Asha", 80000, bonus_pct=-5)
    with pytest.raises(ValueError):
        Manager("Ravi", 100000, team_size=-1)
