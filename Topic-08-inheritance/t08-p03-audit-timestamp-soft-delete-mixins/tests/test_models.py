"""Tests for cooperative hospital billing mixins and MRO."""

import pytest

from hospital_billing.models import (
    AuditMixin,
    Base,
    Invoice,
    SoftDeleteMixin,
    TimestampMixin,
)


def test_sample_mro_and_save_execution_order() -> None:
    inv = Invoice(invoice_id=77)
    inv.save()

    assert [c.__name__ for c in Invoice.__mro__] == [
        "Invoice",
        "AuditMixin",
        "TimestampMixin",
        "SoftDeleteMixin",
        "Base",
        "object",
    ]
    assert inv.log == [
        "audit:begin",
        "timestamp:set",
        "softdelete:check",
        "base:persisted",
    ]
    assert inv.persisted is True


def test_timestamps_set_and_created_at_preserved() -> None:
    inv = Invoice(invoice_id=10)
    assert inv.created_at is None
    assert inv.updated_at is None

    inv.save()
    first_created = inv.created_at
    first_updated = inv.updated_at
    assert first_created is not None
    assert first_updated is not None

    inv.save()
    assert inv.created_at == first_created
    assert inv.updated_at is not None
    assert inv.updated_at >= first_updated


def test_audit_trail_records_each_save() -> None:
    inv = Invoice(invoice_id=22)
    inv.save()
    inv.save()
    assert inv.audit_trail == ["saved", "saved"]


def test_soft_delete_blocks_save_until_restored() -> None:
    inv = Invoice(invoice_id=33)
    inv.save()
    inv.soft_delete()
    assert inv.is_deleted is True
    assert inv.deleted_at is not None

    with pytest.raises(ValueError, match="soft-deleted"):
        inv.save()

    inv.restore()
    assert inv.is_deleted is False
    assert inv.deleted_at is None
    inv.save()


def test_reusable_subset_of_mixins_in_another_model() -> None:
    class PaymentReceipt(TimestampMixin, Base):
        def __init__(self, receipt_id: int) -> None:
            self.receipt_id = receipt_id
            super().__init__()

    receipt = PaymentReceipt(5)
    receipt.save()
    assert receipt.log == ["timestamp:set", "base:persisted"]
    assert receipt.created_at is not None


def test_mixin_inheritance_and_invalid_invoice_id() -> None:
    inv = Invoice(invoice_id=1)
    assert isinstance(inv, AuditMixin)
    assert isinstance(inv, TimestampMixin)
    assert isinstance(inv, SoftDeleteMixin)
    assert isinstance(inv, Base)

    with pytest.raises(ValueError):
        Invoice(invoice_id=0)
    with pytest.raises(ValueError):
        Invoice(invoice_id=-7)
