"""Isolated pytest suite for sales summary CSV reporting."""

from pathlib import Path

import pytest

from sales_report.report import write_summary


@pytest.fixture
def sales_data() -> list[dict[str, object]]:
    """Return a fresh copy of sample sales records per test."""
    return [
        {"region": "South", "amount": 100},
        {"region": "North", "amount": 150},
        {"region": "North", "amount": 100},
    ]


def test_sample_write_summary_contents(
    sales_data: list[dict[str, object]], tmp_path: Path
) -> None:
    report_file = tmp_path / "summary.csv"
    returned = write_summary(sales_data, report_file)

    assert returned == report_file
    assert report_file.read_text(encoding="utf-8") == (
        "region,total\nNorth,250\nSouth,100\n"
    )


def test_fixture_isolation_when_mutating_sales_data(
    sales_data: list[dict[str, object]], tmp_path: Path
) -> None:
    sales_data.append({"region": "East", "amount": 75})
    report_file = tmp_path / "mutated.csv"
    write_summary(sales_data, report_file)

    assert report_file.read_text(encoding="utf-8") == (
        "region,total\nEast,75\nNorth,250\nSouth,100\n"
    )


def test_sorts_multiple_regions_alphabetically(tmp_path: Path) -> None:
    records = [
        {"region": "West", "amount": 40},
        {"region": "East", "amount": 10},
        {"region": "North", "amount": 20},
        {"region": "South", "amount": 30},
    ]
    out_file = tmp_path / "nested" / "daily.csv"
    write_summary(records, out_file)

    lines = out_file.read_text(encoding="utf-8").splitlines()
    assert lines == [
        "region,total",
        "East,10",
        "North,20",
        "South,30",
        "West,40",
    ]


def test_empty_sales_writes_header_only(tmp_path: Path) -> None:
    out_file = tmp_path / "empty.csv"
    write_summary([], out_file)
    assert out_file.read_text(encoding="utf-8") == "region,total\n"


def test_overwrite_existing_file_in_tmp_path(
    sales_data: list[dict[str, object]], tmp_path: Path
) -> None:
    out_file = tmp_path / "report.csv"
    out_file.write_text("stale,data\n", encoding="utf-8")

    write_summary(sales_data, out_file)
    assert out_file.read_text(encoding="utf-8") == (
        "region,total\nNorth,250\nSouth,100\n"
    )


def test_rejects_invalid_sales_records(tmp_path: Path) -> None:
    out_file = tmp_path / "invalid.csv"
    with pytest.raises(ValueError):
        write_summary([{"region": "", "amount": 100}], out_file)
    with pytest.raises(TypeError):
        write_summary([{"region": "North", "amount": "bad"}], out_file)
    with pytest.raises(TypeError):
        write_summary([{"region": "North", "amount": True}], out_file)
