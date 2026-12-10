"""Tests for API error hierarchy, chaining, and sanitized responses."""

import logging

import pytest

from api_errors.errors import (
    AppError,
    ServiceUnavailable,
    UserNotFound,
    call_upstream,
    to_response,
)


def test_sample_error_responses() -> None:
    assert to_response(UserNotFound(42)) == (
        404,
        {"error": {"code": "USER_NOT_FOUND", "message": "User 42 not found"}},
    )
    assert to_response(ServiceUnavailable("orders")) == (
        503,
        {"error": {"code": "SERVICE_UNAVAILABLE", "message": "orders is unavailable"}},
    )
    assert to_response(ValueError("db password is x")) == (
        500,
        {"error": {"code": "INTERNAL", "message": "Internal server error"}},
    )


def test_timeout_wrapped_with_raise_from_and_cause_logged_not_leaked(
    caplog: pytest.LogCaptureFixture,
) -> None:
    def failing_orders() -> str:
        raise TimeoutError("secret upstream host 10.1.2.3 timed out")

    with pytest.raises(ServiceUnavailable) as exc_info:
        call_upstream("orders", failing_orders)

    wrapped = exc_info.value
    assert isinstance(wrapped.__cause__, TimeoutError)

    with caplog.at_level(logging.ERROR):
        status, body = to_response(wrapped)

    assert status == 503
    assert body == {
        "error": {"code": "SERVICE_UNAVAILABLE", "message": "orders is unavailable"}
    }
    assert "10.1.2.3" not in str(body)
    assert "10.1.2.3" in caplog.text


def test_unknown_exception_logged_without_leaking_message(
    caplog: pytest.LogCaptureFixture,
) -> None:
    with caplog.at_level(logging.ERROR):
        status, body = to_response(ValueError("db password is x"))

    assert status == 500
    assert body == {"error": {"code": "INTERNAL", "message": "Internal server error"}}
    assert "db password is x" not in str(body)
    assert "db password is x" in caplog.text


def test_custom_app_error_subclass_uses_unified_contract() -> None:
    class ForbiddenError(AppError):
        status_code = 403
        code = "FORBIDDEN"

    assert to_response(ForbiddenError("Access denied")) == (
        403,
        {"error": {"code": "FORBIDDEN", "message": "Access denied"}},
    )


def test_call_upstream_returns_value_on_success() -> None:
    assert call_upstream("orders", lambda: "ok") == "ok"


def test_exception_inheritance_hierarchy() -> None:
    assert issubclass(UserNotFound, AppError)
    assert issubclass(ServiceUnavailable, AppError)
