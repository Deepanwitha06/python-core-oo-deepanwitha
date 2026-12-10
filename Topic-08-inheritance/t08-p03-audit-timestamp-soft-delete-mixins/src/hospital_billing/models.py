"""Cooperative mixins and MRO demonstration for hospital billing models."""

from __future__ import annotations

from datetime import datetime, timezone


class Base:
    """Base persistence model at the end of the cooperative save chain."""

    def __init__(self, *args: object, **kwargs: object) -> None:
        """Initialize persistence tracking and execution log."""
        super().__init__(*args, **kwargs)
        self.log: list[str] = []
        self.persisted: bool = False

    def save(self) -> None:
        """Persist the model and record the terminal base step."""
        self.log.append("base:persisted")
        self.persisted = True


class AuditMixin:
    """Mixin that records an audit entry before delegating save."""

    log: list[str]

    def __init__(self, *args: object, **kwargs: object) -> None:
        """Initialize audit trail storage cooperatively."""
        super().__init__(*args, **kwargs)
        self.audit_trail: list[str] = []

    def save(self) -> None:
        """Record audit step and delegate along the MRO."""
        self.log.append("audit:begin")
        self.audit_trail.append("saved")
        super().save()  # type: ignore[misc]


class TimestampMixin:
    """Mixin that sets creation and update timestamps on save."""

    log: list[str]

    def __init__(self, *args: object, **kwargs: object) -> None:
        """Initialize timestamp fields cooperatively."""
        super().__init__(*args, **kwargs)
        self.created_at: datetime | None = None
        self.updated_at: datetime | None = None

    def save(self) -> None:
        """Stamp creation/update times and delegate along the MRO."""
        self.log.append("timestamp:set")
        now = datetime.now(timezone.utc)
        if self.created_at is None:
            self.created_at = now
        self.updated_at = now
        super().save()  # type: ignore[misc]


class SoftDeleteMixin:
    """Mixin that guards saves against soft-deleted records."""

    log: list[str]

    def __init__(self, *args: object, **kwargs: object) -> None:
        """Initialize soft-delete state cooperatively."""
        super().__init__(*args, **kwargs)
        self.is_deleted: bool = False
        self.deleted_at: datetime | None = None

    def soft_delete(self) -> None:
        """Mark the record as soft-deleted instead of removing it."""
        self.is_deleted = True
        self.deleted_at = datetime.now(timezone.utc)

    def restore(self) -> None:
        """Restore a soft-deleted record."""
        self.is_deleted = False
        self.deleted_at = None

    def save(self) -> None:
        """Verify record is active before delegating persistence."""
        self.log.append("softdelete:check")
        if self.is_deleted:
            raise ValueError("Cannot save a soft-deleted record")
        super().save()  # type: ignore[misc]


class Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base):
    """Hospital billing invoice combining audit, timestamp, and soft-delete mixins."""

    def __init__(self, invoice_id: int) -> None:
        """Initialize an invoice with a positive ID."""
        if isinstance(invoice_id, bool) or invoice_id <= 0:
            raise ValueError("Invoice ID must be a positive integer")
        self.invoice_id = invoice_id
        super().__init__()


def main() -> None:
    """Run the sample hospital invoice mixin and MRO scenario."""
    inv = Invoice(invoice_id=77)
    inv.save()
    print([c.__name__ for c in Invoice.__mro__])
    print(inv.log)


if __name__ == "__main__":
    main()
