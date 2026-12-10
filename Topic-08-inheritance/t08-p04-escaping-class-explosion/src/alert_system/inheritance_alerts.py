"""Inheritance-based alert hierarchy showing combinatorial class explosion."""

from __future__ import annotations

from typing import ClassVar


class BaseAlert:
    """Base alert class combining a channel label and a priority label."""

    channel_name: ClassVar[str] = ""
    priority_label: ClassVar[str] = "NORMAL"

    def send(self, message: str) -> str:
        """Format and return an alert dispatch string."""
        if not message or not message.strip():
            raise ValueError("Alert message must not be empty")
        return f"{self.channel_name}[{self.priority_label}]: {message}"


class EmailAlert(BaseAlert):
    """Normal-priority email alert."""

    channel_name: ClassVar[str] = "EMAIL"


class SmsAlert(BaseAlert):
    """Normal-priority SMS alert."""

    channel_name: ClassVar[str] = "SMS"


class SlackAlert(BaseAlert):
    """Normal-priority Slack alert."""

    channel_name: ClassVar[str] = "SLACK"


class UrgentEmailAlert(EmailAlert):
    """Urgent-priority email alert."""

    priority_label: ClassVar[str] = "URGENT"


class UrgentSmsAlert(SmsAlert):
    """Urgent-priority SMS alert."""

    priority_label: ClassVar[str] = "URGENT"


class UrgentSlackAlert(SlackAlert):
    """Urgent-priority Slack alert."""

    priority_label: ClassVar[str] = "URGENT"
