"""Composition-based alert design replacing the combinatorial class hierarchy."""

from __future__ import annotations

from typing import Protocol


class Channel(Protocol):
    """Protocol for alert delivery channels."""

    @property
    def label(self) -> str:
        """Return the channel identifier label."""


class Priority(Protocol):
    """Protocol for alert priority levels."""

    @property
    def label(self) -> str:
        """Return the priority level label."""


class EmailChannel:
    """Email delivery channel."""

    @property
    def label(self) -> str:
        """Return the EMAIL channel label."""
        return "EMAIL"


class SmsChannel:
    """SMS delivery channel."""

    @property
    def label(self) -> str:
        """Return the SMS channel label."""
        return "SMS"


class SlackChannel:
    """Slack delivery channel."""

    @property
    def label(self) -> str:
        """Return the SLACK channel label."""
        return "SLACK"


class Normal:
    """Normal alert priority."""

    @property
    def label(self) -> str:
        """Return the NORMAL priority label."""
        return "NORMAL"


class Urgent:
    """Urgent alert priority."""

    @property
    def label(self) -> str:
        """Return the URGENT priority label."""
        return "URGENT"


class Alert:
    """Alert composed of independent channel and priority objects."""

    def __init__(self, channel: Channel, priority: Priority) -> None:
        """Initialize an alert with a channel and a priority."""
        self.channel = channel
        self.priority = priority

    def send(self, message: str) -> str:
        """Format and return an alert dispatch string."""
        if not message or not message.strip():
            raise ValueError("Alert message must not be empty")
        return f"{self.channel.label}[{self.priority.label}]: {message}"


def main() -> None:
    """Run the sample composition-based alert scenario."""
    print(Alert(channel=SmsChannel(), priority=Urgent()).send("Disk full"))
    print(Alert(channel=EmailChannel(), priority=Normal()).send("Weekly report"))


if __name__ == "__main__":
    main()
