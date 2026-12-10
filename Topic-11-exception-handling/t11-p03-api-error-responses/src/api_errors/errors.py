"""Application exception hierarchy, chaining, and consistent API error responses."""

from __future__ import annotations

import logging
from collections.abc import Callable
from typing import TypeVar

logger = logging.getLogger(__name__)
T = TypeVar("T")


class AppError(Exception):
    """Base application error carrying an HTTP status code and machine error code."""

    status_code: int = 500
    code: str = "APP_ERROR"

    def __init__(self, message: str) -> None:
        """Initialize application error with a public-safe message."""
        super().__init__(message)
        self.message = message


class UserNotFound(AppError):
    """Raised when a requested user does not exist."""

    status_code = 404
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: int | str) -> None:
        """Initialize 404 error for the missing user identifier."""
        self.user_id = user_id
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    """Raised when an upstream dependency fails or times out."""

    status_code = 503
    code = "SERVICE_UNAVAILABLE"

    def __init__(self, service: str) -> None:
        """Initialize 503 error for the failing upstream service name."""
        self.service = service
        super().__init__(f"{service} is unavailable")


def call_upstream(service: str, operation: Callable[[], T]) -> T:
    """Execute an upstream call, wrapping TimeoutError via exception chaining."""
    try:
        return operation()
    except TimeoutError as exc:
        raise ServiceUnavailable(service) from exc


def to_response(exc: BaseException) -> tuple[int, dict[str, dict[str, str]]]:
    """Convert any exception into a consistent (status, body) API error tuple."""
    if isinstance(exc, AppError):
        if exc.__cause__ is not None:
            logger.error(
                "AppError %s caused by %r",
                exc.code,
                exc.__cause__,
                exc_info=exc.__cause__,
            )
        return (
            exc.status_code,
            {"error": {"code": exc.code, "message": str(exc)}},
        )

    logger.error("Unhandled internal error: %r", exc, exc_info=exc)
    return (
        500,
        {"error": {"code": "INTERNAL", "message": "Internal server error"}},
    )


def main() -> None:
    """Run the sample API error response scenarios."""
    print(to_response(UserNotFound(42)))

    def _timeout_orders() -> str:
        raise TimeoutError("orders socket timed out at 10.0.0.12:5432")

    try:
        call_upstream("orders", _timeout_orders)
    except ServiceUnavailable as exc:
        print(to_response(exc))

    print(to_response(ValueError("db password is x")))


if __name__ == "__main__":
    main()
