"""Unit tests for PaymentService using unittest.mock.Mock and socket blocking."""

import socket
from unittest.mock import Mock, call

import pytest

from payment_service.service import GatewayTimeout, PaymentService


def test_pay_returns_paid_on_success_and_calls_gateway_once() -> None:
    gateway = Mock()
    gateway.charge.return_value = {"status": "ok"}
    service = PaymentService(gateway)

    assert service.pay(500, "tok_123") == "PAID"
    gateway.charge.assert_called_once_with(500, "tok_123")


def test_pay_retries_three_times_on_timeout_then_returns_failed() -> None:
    gateway = Mock()
    gateway.charge.side_effect = GatewayTimeout
    service = PaymentService(gateway)

    assert service.pay(500, "tok_123") == "FAILED"
    assert gateway.charge.call_count == 3
    gateway.charge.assert_has_calls([call(500, "tok_123")] * 3)


def test_pay_succeeds_after_transient_timeouts() -> None:
    gateway = Mock()
    gateway.charge.side_effect = [
        GatewayTimeout("first timeout"),
        GatewayTimeout("second timeout"),
        {"status": "ok"},
    ]
    service = PaymentService(gateway)

    assert service.pay(500, "tok_123") == "PAID"
    assert gateway.charge.call_count == 3


def test_pay_returns_failed_on_non_ok_status_without_retry() -> None:
    gateway = Mock()
    gateway.charge.return_value = {"status": "declined"}
    service = PaymentService(gateway)

    assert service.pay(500, "tok_123") == "FAILED"
    gateway.charge.assert_called_once_with(500, "tok_123")


def test_pay_rejects_invalid_inputs_without_calling_gateway() -> None:
    gateway = Mock()
    service = PaymentService(gateway)

    with pytest.raises(ValueError):
        service.pay(0, "tok_123")
    with pytest.raises(ValueError):
        service.pay(500, "   ")

    gateway.charge.assert_not_called()


def test_network_sockets_are_blocked_in_tests() -> None:
    with pytest.raises(RuntimeError, match="Network sockets are blocked"):
        socket.socket()
    with pytest.raises(RuntimeError, match="Network sockets are blocked"):
        socket.create_connection(("example.com", 443))
