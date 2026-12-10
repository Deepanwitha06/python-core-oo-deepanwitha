"""Tests for insurance premium Template Method engine."""

import pytest

from insurance_premium.policy import HealthPolicy, MotorPolicy, Policy


def test_sample_health_and_motor_premiums() -> None:
    assert HealthPolicy(age=45, sum_insured=500000, smoker=True).premium() == 7500.0
    assert MotorPolicy(idv=600000, ncb_pct=20).premium() == 14400.0


def test_abstract_policy_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        Policy()  # type: ignore[abstract]


def test_health_policy_age_and_smoker_boundaries() -> None:
    assert HealthPolicy(age=39, sum_insured=500000, smoker=False).premium() == 5000.0
    assert HealthPolicy(age=40, sum_insured=500000, smoker=False).premium() == 6000.0
    assert HealthPolicy(age=30, sum_insured=500000, smoker=True).premium() == 6500.0


def test_motor_policy_ncb_variants() -> None:
    assert MotorPolicy(idv=600000, ncb_pct=0).premium() == 18000.0
    assert MotorPolicy(idv=500000, ncb_pct=50).premium() == 7500.0


def test_template_method_executes_steps_in_order() -> None:
    calls: list[str] = []

    class CustomPolicy(Policy):
        def base_premium(self) -> float:
            calls.append("base")
            return 1000.0

        def risk_loading(self) -> float:
            calls.append("loading")
            return 250.0

        def discounts(self) -> float:
            calls.append("discounts")
            return 100.0

    assert CustomPolicy().premium() == 1150.0
    assert calls == ["base", "loading", "discounts"]


def test_rejects_invalid_health_and_motor_inputs() -> None:
    with pytest.raises(ValueError):
        HealthPolicy(age=0, sum_insured=500000)
    with pytest.raises(ValueError):
        HealthPolicy(age=30, sum_insured=-100)
    with pytest.raises(ValueError):
        MotorPolicy(idv=0, ncb_pct=10)
    with pytest.raises(ValueError):
        MotorPolicy(idv=500000, ncb_pct=120)
