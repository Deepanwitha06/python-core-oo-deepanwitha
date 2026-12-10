"""Shared behavioral tests verifying inheritance and composition alerts."""

from typing import Protocol

import pytest

from alert_system.composition_alerts import (
    Alert,
    EmailChannel,
    Normal,
    SlackChannel,
    SmsChannel,
    Urgent,
)
from alert_system.inheritance_alerts import (
    BaseAlert,
    EmailAlert,
    SlackAlert,
    SmsAlert,
    UrgentEmailAlert,
    UrgentSlackAlert,
    UrgentSmsAlert,
)


class AlertSender(Protocol):
    def send(self, message: str) -> str: ...


ALERT_CASES: list[tuple[AlertSender, AlertSender, str, str]] = [
    (
        UrgentSmsAlert(),
        Alert(channel=SmsChannel(), priority=Urgent()),
        "Disk full",
        "SMS[URGENT]: Disk full",
    ),
    (
        EmailAlert(),
        Alert(channel=EmailChannel(), priority=Normal()),
        "Weekly report",
        "EMAIL[NORMAL]: Weekly report",
    ),
    (
        SmsAlert(),
        Alert(channel=SmsChannel(), priority=Normal()),
        "OTP sent",
        "SMS[NORMAL]: OTP sent",
    ),
    (
        UrgentEmailAlert(),
        Alert(channel=EmailChannel(), priority=Urgent()),
        "Database down",
        "EMAIL[URGENT]: Database down",
    ),
    (
        SlackAlert(),
        Alert(channel=SlackChannel(), priority=Normal()),
        "Deploy finished",
        "SLACK[NORMAL]: Deploy finished",
    ),
    (
        UrgentSlackAlert(),
        Alert(channel=SlackChannel(), priority=Urgent()),
        "CPU > 95%",
        "SLACK[URGENT]: CPU > 95%",
    ),
]


@pytest.mark.parametrize(
    ("inherited_alert", "composed_alert", "message", "expected"),
    ALERT_CASES,
)
def test_inheritance_and_composition_produce_identical_outputs(
    inherited_alert: AlertSender,
    composed_alert: AlertSender,
    message: str,
    expected: str,
) -> None:
    assert inherited_alert.send(message) == expected
    assert composed_alert.send(message) == expected


def test_inheritance_hierarchy_has_at_least_six_concrete_subclasses() -> None:
    subclasses = [
        EmailAlert,
        SmsAlert,
        SlackAlert,
        UrgentEmailAlert,
        UrgentSmsAlert,
        UrgentSlackAlert,
    ]
    assert len(subclasses) >= 6
    assert all(issubclass(cls, BaseAlert) for cls in subclasses)


def test_composition_supports_new_priority_without_multiplying_classes() -> None:
    class Critical:
        @property
        def label(self) -> str:
            return "CRITICAL"

    alert = Alert(channel=SlackChannel(), priority=Critical())
    assert alert.send("Region outage") == "SLACK[CRITICAL]: Region outage"


def test_both_versions_reject_empty_message() -> None:
    with pytest.raises(ValueError):
        EmailAlert().send("   ")
    with pytest.raises(ValueError):
        Alert(channel=EmailChannel(), priority=Normal()).send("")
