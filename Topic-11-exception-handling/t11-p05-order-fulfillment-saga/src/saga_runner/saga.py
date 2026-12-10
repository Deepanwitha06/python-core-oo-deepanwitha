"""Order fulfillment Saga runner with reverse-order compensations."""

from __future__ import annotations

import logging
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import TypeAlias

logger = logging.getLogger(__name__)

DEFAULT_COMPENSATION_NAMES: dict[str, str] = {
    "reserve_stock": "release_stock",
    "charge_card": "refund",
    "create_shipment": "cancel_shipment",
}


def _noop() -> None:
    """Default no-op compensation action when none is supplied."""


@dataclass(frozen=True)
class SagaStep:
    """Represent a forward step and its compensating rollback action."""

    name: str
    action: Callable[[], object]
    compensate: Callable[[], object] = _noop
    compensate_name: str | None = None

    @property
    def rollback_label(self) -> str:
        """Return the label logged when running this step's compensation."""
        if self.compensate_name:
            return self.compensate_name
        return DEFAULT_COMPENSATION_NAMES.get(self.name, f"compensate_{self.name}")


StepInput: TypeAlias = (
    SagaStep
    | tuple[str, Callable[[], object]]
    | tuple[str, Callable[[], object], Callable[[], object]]
    | tuple[str, Callable[[], object], Callable[[], object], str]
)


def _normalize_step(step: StepInput) -> SagaStep:
    """Normalize a SagaStep or tuple definition into a SagaStep."""
    if isinstance(step, SagaStep):
        return step
    if len(step) == 2:
        name, action = step
        return SagaStep(name=name, action=action)
    if len(step) == 3:
        name, action, compensate = step
        return SagaStep(name=name, action=action, compensate=compensate)
    if len(step) == 4:
        name, action, compensate, compensate_name = step
        return SagaStep(
            name=name,
            action=action,
            compensate=compensate,
            compensate_name=compensate_name,
        )
    raise ValueError("Invalid Saga step specification")


def _compensate_completed(completed: list[SagaStep], log: list[str]) -> None:
    """Run compensations in reverse order, logging and continuing on errors."""
    for done_step in reversed(completed):
        label = done_step.rollback_label
        try:
            done_step.compensate()
        except Exception as comp_exc:  # noqa: BLE001
            logger.error("Compensation %s failed: %s", label, comp_exc)
            log.append(f"{label}:FAILED")
        else:
            log.append(f"{label}:ok")


def run_saga(steps: Iterable[StepInput]) -> list[str]:
    """Execute steps in order and run reverse compensations upon failure."""
    log: list[str] = []
    completed: list[SagaStep] = []

    for raw_step in steps:
        step = _normalize_step(raw_step)
        try:
            step.action()
        except Exception as exc:  # noqa: BLE001
            logger.error("Saga step %s failed: %s", step.name, exc)
            log.append(f"{step.name}:FAILED")
            _compensate_completed(completed, log)
            break
        else:
            log.append(f"{step.name}:ok")
            completed.append(step)

    return log


def main() -> None:
    """Run the sample order fulfillment Saga rollback scenario."""

    def ok() -> None:
        return None

    def fail() -> None:
        raise RuntimeError("Shipment service unreachable")

    steps: list[StepInput] = [
        ("reserve_stock", ok),
        ("charge_card", ok),
        ("create_shipment", fail),
    ]
    print(run_saga(steps))


if __name__ == "__main__":
    main()
