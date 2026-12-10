"""PaymentService with retry on GatewayTimeout and testable gateway injection."""

from __future__ import annotations

from collections.abc import Mapping
from typing import ClassVar, Protocol
from unittest.mock import Mock


class GatewayTimeout(TimeoutError):
    """Raised when the external payment gateway times out."""


class PaymentGateway(Protocol):
    """Protocol representing an external payment gateway client."""

    def charge(self, amount: float, token: str) -> Mapping[str, object]:
        """Charge the given amount using a payment token."""


class PaymentService:
    """Service that charges a payment gateway with bounded timeout retries."""

    MAX_ATTEMPTS: ClassVar[int] = 3

    def __init__(
        self,
        gateway: PaymentGateway,
        max_attempts: int = MAX_ATTEMPTS,
    ) -> None:
        """Initialize the payment service with an injected gateway."""
        if isinstance(max_attempts, bool) or max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")
        self.gateway = gateway
        self.max_attempts = max_attempts

    def pay(self, amount: float, token: str) -> str:
        """Charge amount and return 'PAID' on success or 'FAILED' after retries."""
        if isinstance(amount, bool) or amount <= 0:
            raise ValueError("Payment amount must be positive")
        if not token or not token.strip():
            raise ValueError("Payment token must not be empty")

        for _ in range(self.max_attempts):
            try:
                response = self.gateway.charge(amount, token)
            except GatewayTimeout:
                continue
            return "PAID" if response.get("status") == "ok" else "FAILED"

        return "FAILED"


def main() -> None:
    """Run the sample payment service scenario using a mocked gateway."""
    gateway = Mock()
    service = PaymentService(gateway)

    gateway.charge.return_value = {"status": "ok"}
    print(repr(service.pay(500, "tok_123")))

    gateway.charge.side_effect = GatewayTimeout
    print(repr(service.pay(500, "tok_123")))


if __name__ == "__main__":
    main()
