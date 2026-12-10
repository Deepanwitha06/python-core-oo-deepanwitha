"""Tests for safe CSV upload processor and lock cleanup."""

from pathlib import Path

import pytest

from csv_upload.processor import InvalidAmountError, parse_amount, process_csv


def test_sample_csv_partial_failure_handling(tmp_path: Path) -> None:
    csv_file = tmp_path / "payments.csv"
    lock_file = tmp_path / "payments.csv.lock"
    csv_file.write_text("id,amount\n1,100\n2,abc\n3,300\n", encoding="utf-8")

    result = process_csv(csv_file, lock_path=lock_file)

    assert result == {
        "processed": 2,
        "failed": [(3, "invalid amount: abc")],
        "total": 400,
    }
    assert not lock_file.exists()


def test_lock_file_removed_even_when_csv_missing(tmp_path: Path) -> None:
    missing_csv = tmp_path / "missing.csv"
    lock_file = tmp_path / "upload.lock"

    with pytest.raises(FileNotFoundError):
        process_csv(missing_csv, lock_path=lock_file)

    assert not lock_file.exists()


def test_lock_file_removed_on_unexpected_exception(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    csv_file = tmp_path / "payments.csv"
    lock_file = tmp_path / "payments.csv.lock"
    csv_file.write_text("id,amount\n1,100\n", encoding="utf-8")

    def boom(_: str | None) -> int:
        raise RuntimeError("unexpected failure")

    monkeypatch.setattr("csv_upload.processor.parse_amount", boom)

    with pytest.raises(RuntimeError, match="unexpected failure"):
        process_csv(csv_file, lock_path=lock_file)

    assert not lock_file.exists()


def test_collects_multiple_bad_rows_and_sums_valid_rows(tmp_path: Path) -> None:
    csv_file = tmp_path / "batch.csv"
    csv_file.write_text(
        "id,amount\n1,50\n2,-10\n3,oops\n4,150\n",
        encoding="utf-8",
    )

    result = process_csv(csv_file)
    assert result == {
        "processed": 2,
        "failed": [(3, "invalid amount: -10"), (4, "invalid amount: oops")],
        "total": 200,
    }


def test_parse_amount_raises_invalid_amount_error() -> None:
    assert parse_amount("250") == 250
    with pytest.raises(InvalidAmountError, match="invalid amount: missing"):
        parse_amount(None)
    with pytest.raises(InvalidAmountError, match="invalid amount: xyz"):
        parse_amount("xyz")


def test_header_only_csv_returns_zero_counts(tmp_path: Path) -> None:
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("id,amount\n", encoding="utf-8")
    assert process_csv(csv_file) == {"processed": 0, "failed": [], "total": 0}
