"""Tests for the savings account implementation."""

import pytest

from savings_account.account import Account


def test_sample_account_operations() -> None:
    acc = Account("Asha", 1000)
    acc.deposit(500)
    acc.withdraw(200)
    assert acc.balance == 1300

    with pytest.raises(ValueError, match="Insufficient balance"):
        acc.withdraw(5000)
    assert acc.balance == 1300


def test_default_zero_balance_and_exact_withdrawal() -> None:
    acc = Account("Ravi")
    assert acc.owner == "Ravi"
    assert acc.balance == 0

    acc.deposit(250.5)
    acc.withdraw(250.5)
    assert acc.balance == 0.0


def test_rejects_non_positive_deposit() -> None:
    acc = Account("Asha", 500)
    with pytest.raises(ValueError):
        acc.deposit(0)
    with pytest.raises(ValueError):
        acc.deposit(-100)
    assert acc.balance == 500


def test_rejects_non_positive_withdrawal() -> None:
    acc = Account("Asha", 500)
    with pytest.raises(ValueError):
        acc.withdraw(0)
    with pytest.raises(ValueError):
        acc.withdraw(-50)
    assert acc.balance == 500


def test_rejects_invalid_initial_state_and_direct_balance_mutation() -> None:
    with pytest.raises(ValueError):
        Account("", 100)
    with pytest.raises(ValueError):
        Account("Asha", -1)

    acc = Account("Asha", 100)
    with pytest.raises(AttributeError):
        acc.balance = 9999  # type: ignore[misc]
