"""Tests for ATM withdrawal flow."""

import pytest

from atm_withdrawal.atm import atm_withdraw


def test_sample_atm_withdraw_cases(capsys: pytest.CaptureFixture[str]) -> None:
    assert atm_withdraw(2000, "500") == 1500
    assert atm_withdraw(2000, "abc") == 2000
    assert atm_withdraw(2000, "2500") == 2000

    output = capsys.readouterr().out.strip().splitlines()
    assert output == [
        "Dispensed 500. Balance: 1500",
        "Please enter a valid number",
        "Insufficient funds. Balance: 2000",
    ]


def test_exact_balance_withdrawal(capsys: pytest.CaptureFixture[str]) -> None:
    assert atm_withdraw(1000, "1000") == 0
    assert capsys.readouterr().out.strip() == "Dispensed 1000. Balance: 0"


def test_rejects_zero_and_negative_amounts(capsys: pytest.CaptureFixture[str]) -> None:
    assert atm_withdraw(2000, "0") == 2000
    assert atm_withdraw(2000, "-100") == 2000
    output = capsys.readouterr().out.strip().splitlines()
    assert output == [
        "Please enter a valid number",
        "Please enter a valid number",
    ]


def test_trims_whitespace_around_valid_amount(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert atm_withdraw(2000, "  300  ") == 1700
    assert capsys.readouterr().out.strip() == "Dispensed 300. Balance: 1700"


def test_rejects_negative_initial_balance() -> None:
    with pytest.raises(ValueError):
        atm_withdraw(-100, "50")
