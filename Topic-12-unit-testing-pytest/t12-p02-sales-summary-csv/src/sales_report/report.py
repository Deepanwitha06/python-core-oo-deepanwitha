"""Sales summary report generator grouping amounts by region."""

from __future__ import annotations

import csv
import tempfile
from collections.abc import Iterable, Mapping
from pathlib import Path


def write_summary(sales: Iterable[Mapping[str, object]], path: Path | str) -> Path:
    """Group sales amounts by region and write a sorted summary CSV."""
    totals: dict[str, int | float] = {}

    for record in sales:
        region = record.get("region")
        amount = record.get("amount")
        if not isinstance(region, str) or not region.strip():
            raise ValueError("Each sale record must have a non-empty string region")
        if isinstance(amount, bool) or not isinstance(amount, (int, float)):
            raise TypeError("Each sale record must have a numeric amount")

        key = region.strip()
        totals[key] = totals.get(key, 0) + amount

    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["region", "total"])
        for region_name, total_amount in sorted(totals.items()):
            writer.writerow([region_name, total_amount])

    return output_path


def main() -> None:
    """Run the sample sales summary report scenario."""
    sales = [
        {"region": "South", "amount": 100},
        {"region": "North", "amount": 150},
        {"region": "North", "amount": 100},
    ]
    with tempfile.TemporaryDirectory() as tmp_dir:
        out = write_summary(sales, Path(tmp_dir) / "summary.csv")
        print(out.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
