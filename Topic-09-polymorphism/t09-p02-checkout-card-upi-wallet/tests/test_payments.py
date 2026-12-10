"""Tests for duck-typed checkout payment methods."""

import pytest

from checkout_payments.payments import (
    CardPayment,
    PaymentMethod,
    UpiPayment,
    WalletPayment,
    checkout,
)


def test_sample_checkout_output() -> None:
    methods: list[PaymentMethod] = [
        CardPayment("1234"),
        UpiPayment("asha@upi"),
        WalletPayment(balance=700),
    ]
    assert checkout(methods, 500) == [
        "Card ****1234 charged 500.00 (fee 10.00)",
        "UPI asha@upi paid 500.00 (fee 0.00)",
        "Wallet debited 500.00 (balance left 200.00)",
    ]


def test_payment_classes_use_duck_typing_without_shared_base() -> None:
    assert CardPayment.__bases__ == (object,)
    assert UpiPayment.__bases__ == (object,)
    assert WalletPayment.__bases__ == (object,)


def test_custom_duck_typed_payment_works_without_modifying_checkout() -> None:
    class NetBankingPayment:
        def pay(self, amount: float) -> str:
            return f"NetBanking paid {amount:.2f}"

    assert checkout([NetBankingPayment()], 250) == ["NetBanking paid 250.00"]


def test_wallet_deducts_balance_and_rejects_overdraft() -> None:
    wallet = WalletPayment(balance=300)
    assert wallet.pay(200) == "Wallet debited 200.00 (balance left 100.00)"
    with pytest.raises(ValueError, match="Insufficient wallet balance"):
        wallet.pay(150)
    assert wallet.balance == 100.0


def test_rejects_invalid_payment_amounts() -> None:
    with pytest.raises(ValueError):
        checkout([UpiPayment("asha@upi")], 0)
    with pytest.raises(ValueError):
        CardPayment("1234").pay(-50)


def test_rejects_invalid_constructor_arguments() -> None:
    with pytest.raises(ValueError):
        CardPayment("12")
    with pytest.raises(ValueError):
        UpiPayment("invalid-upi")
    with pytest.raises(ValueError):
        WalletPayment(balance=-10)
