"""Tests for order fulfillment Saga runner and rollback compensations."""

import logging

import pytest

from saga_runner.saga import SagaStep, StepInput, run_saga


def test_sample_saga_rolls_back_in_reverse_order() -> None:
    def ok() -> None:
        return None

    def fail() -> None:
        raise RuntimeError("Shipment error")

    steps: list[StepInput] = [
        ("reserve_stock", ok),
        ("charge_card", ok),
        ("create_shipment", fail),
    ]
    assert run_saga(steps) == [
        "reserve_stock:ok",
        "charge_card:ok",
        "create_shipment:FAILED",
        "refund:ok",
        "release_stock:ok",
    ]


def test_all_steps_succeed_without_compensation() -> None:
    executed: list[str] = []
    steps: list[StepInput] = [
        SagaStep("reserve_stock", lambda: executed.append("reserve")),
        SagaStep("charge_card", lambda: executed.append("charge")),
        SagaStep("create_shipment", lambda: executed.append("ship")),
    ]
    assert run_saga(steps) == [
        "reserve_stock:ok",
        "charge_card:ok",
        "create_shipment:ok",
    ]
    assert executed == ["reserve", "charge", "ship"]


def test_first_step_failure_runs_no_compensations() -> None:
    def fail() -> None:
        raise RuntimeError("Out of stock")

    assert run_saga([("reserve_stock", fail), ("charge_card", lambda: None)]) == [
        "reserve_stock:FAILED"
    ]


def test_compensation_failure_is_logged_and_does_not_stop_others(
    caplog: pytest.LogCaptureFixture,
) -> None:
    rollback_calls: list[str] = []

    def failing_refund() -> None:
        rollback_calls.append("refund")
        raise ConnectionError("Payment gateway down")

    def release_stock() -> None:
        rollback_calls.append("release_stock")

    def fail_shipment() -> None:
        raise RuntimeError("Courier timeout")

    steps: list[StepInput] = [
        SagaStep("reserve_stock", lambda: None, release_stock, "release_stock"),
        SagaStep("charge_card", lambda: None, failing_refund, "refund"),
        SagaStep("create_shipment", fail_shipment),
    ]

    with caplog.at_level(logging.ERROR):
        log = run_saga(steps)

    assert log == [
        "reserve_stock:ok",
        "charge_card:ok",
        "create_shipment:FAILED",
        "refund:FAILED",
        "release_stock:ok",
    ]
    assert rollback_calls == ["refund", "release_stock"]
    assert "Compensation refund failed" in caplog.text


def test_three_and_four_tuple_step_inputs() -> None:
    calls: list[str] = []

    def fail() -> None:
        raise ValueError("fail")

    steps: list[StepInput] = [
        ("step_a", lambda: calls.append("a"), lambda: calls.append("undo_a")),
        (
            "step_b",
            lambda: calls.append("b"),
            lambda: calls.append("undo_b"),
            "undo_b",
        ),
        ("step_c", fail),
    ]
    log = run_saga(steps)
    assert log == [
        "step_a:ok",
        "step_b:ok",
        "step_c:FAILED",
        "undo_b:ok",
        "compensate_step_a:ok",
    ]
    assert calls == ["a", "b", "undo_b", "undo_a"]


def test_empty_saga_returns_empty_log() -> None:
    assert run_saga([]) == []
