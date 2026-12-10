"""Safe CSV payment upload processor with with-statement and try/finally cleanup."""

from __future__ import annotations

import csv
import tempfile
from pathlib import Path
from typing import Any


class InvalidAmountError(ValueError):
    """Raised when a payment row contains an invalid amount."""


def parse_amount(raw_amount: str | None) -> int:
    """Parse a positive integer payment amount or raise InvalidAmountError."""
    if raw_amount is None:
        raise InvalidAmountError("invalid amount: missing")
    cleaned = raw_amount.strip()
    try:
        value = int(cleaned)
    except ValueError as exc:
        raise InvalidAmountError(f"invalid amount: {cleaned}") from exc
    if value < 0:
        raise InvalidAmountError(f"invalid amount: {cleaned}")
    return value


def process_csv(
    csv_path: Path | str,
    lock_path: Path | str | None = None,
) -> dict[str, Any]:
    """Process a payments CSV file while guaranteeing file and lock cleanup."""
    source = Path(csv_path)
    lock = Path(lock_path) if lock_path is not None else Path(f"{source}.lock")
    lock.write_text("locked", encoding="utf-8")

    processed = 0
    failed: list[tuple[int, str]] = []
    total = 0

    try:
        with source.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            for line_number, row in enumerate(reader, start=2):
                try:
                    amount = parse_amount(row.get("amount"))
                except InvalidAmountError as exc:
                    failed.append((line_number, str(exc)))
                else:
                    processed += 1
                    total += amount
    finally:
        lock.unlink(missing_ok=True)

    return {"processed": processed, "failed": failed, "total": total}


def main() -> None:
    """Run the sample safe CSV upload processing scenario."""
    sample_csv = "id,amount\n1,100\n2,abc\n3,300\n"
    with tempfile.TemporaryDirectory() as tmp_dir:
        csv_file = Path(tmp_dir) / "payments.csv"
        csv_file.write_text(sample_csv, encoding="utf-8")
        print(process_csv(csv_file))


if __name__ == "__main__":
    main()
