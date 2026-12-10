"""Tests for bulk customer import with ExceptionGroup and except*."""

import pytest

from customer_import.importer import import_customers, validate_batch


def test_sample_bulk_import_output_and_report(
    capsys: pytest.CaptureFixture[str],
) -> None:
    records: list[dict[str, object]] = [
        {"id": 1, "age": 30},
        {"id": 2, "age": -5},
        {"id": 3},
        {"id": 4, "age": "x"},
    ]
    result = import_customers(records)

    assert result == {
        "imported_ids": [1],
        "value_errors": ["id 2: age must be >= 0", "id 4: age must be int"],
        "key_errors": ["id 3: missing age"],
    }

    lines = capsys.readouterr().out.strip().splitlines()
    assert lines == [
        "imported ids: [1]",
        "ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']",
        "KeyError group: ['id 3: missing age']",
    ]


def test_validate_batch_raises_exception_group_with_all_errors() -> None:
    records: list[dict[str, object]] = [
        {"id": 1, "age": 25},
        {"id": 2, "age": -1},
        {"id": 3},
    ]
    imported: list[object] = []

    with pytest.raises(ExceptionGroup) as exc_info:
        validate_batch(records, imported)

    assert imported == [1]
    types = [type(exc) for exc in exc_info.value.exceptions]
    assert types == [ValueError, KeyError]


def test_only_value_errors_grouped(capsys: pytest.CaptureFixture[str]) -> None:
    result = import_customers([{"id": 10, "age": "bad"}, {"id": 11, "age": True}])
    assert result == {
        "imported_ids": [],
        "value_errors": ["id 10: age must be int", "id 11: age must be int"],
        "key_errors": [],
    }
    output = capsys.readouterr().out
    assert "ValueError group:" in output
    assert "KeyError group:" not in output


def test_only_key_errors_grouped(capsys: pytest.CaptureFixture[str]) -> None:
    result = import_customers([{"id": 10}, {"age": 20}])
    assert result == {
        "imported_ids": [],
        "value_errors": [],
        "key_errors": ["id 10: missing age", "missing id"],
    }
    output = capsys.readouterr().out
    assert "KeyError group:" in output
    assert "ValueError group:" not in output


def test_all_valid_records_succeed() -> None:
    records = [{"id": 1, "age": 0}, {"id": 2, "age": 42}]
    imported = validate_batch(records)
    assert imported == [1, 2]


def test_empty_records_batch() -> None:
    assert import_customers([]) == {
        "imported_ids": [],
        "value_errors": [],
        "key_errors": [],
    }
