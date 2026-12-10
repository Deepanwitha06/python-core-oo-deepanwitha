"""Tests for Patient dataclass safe default_factory behavior."""

import pytest

from patient_records.patient import Patient


def test_sample_patients_do_not_share_allergies_list() -> None:
    p1 = Patient("Asha", 34)
    p1.allergies.append("penicillin")
    p2 = Patient("Ravi", 41)

    assert repr(p1) == "Patient(name='Asha', age=34, allergies=['penicillin'])"
    assert p2.allergies == []
    assert p1.allergies is not p2.allergies


def test_explicit_allergies_list_preserved() -> None:
    p = Patient("Meena", 28, allergies=["peanuts", "dust"])
    assert p.allergies == ["peanuts", "dust"]


def test_zero_age_allowed() -> None:
    newborn = Patient("Baby", 0)
    assert newborn.age == 0
    assert newborn.allergies == []


def test_rejects_empty_name() -> None:
    with pytest.raises(ValueError):
        Patient("   ", 34)


def test_rejects_negative_or_bool_age() -> None:
    with pytest.raises(ValueError):
        Patient("Asha", -1)
    with pytest.raises(ValueError):
        Patient("Asha", True)
