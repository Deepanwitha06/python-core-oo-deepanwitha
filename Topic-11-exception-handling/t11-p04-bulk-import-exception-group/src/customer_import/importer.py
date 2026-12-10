"""Bulk customer import validating batches via ExceptionGroup and except*."""

from __future__ import annotations

from collections.abc import Iterable, Mapping


def validate_customer(record: Mapping[str, object]) -> object:
    """Validate a single customer record and return its ID."""
    if "id" not in record:
        raise KeyError("missing id")
    customer_id = record["id"]
    if "age" not in record:
        raise KeyError(f"id {customer_id}: missing age")

    age = record["age"]
    if isinstance(age, bool) or not isinstance(age, int):
        raise ValueError(f"id {customer_id}: age must be int")  # noqa: TRY004
    if age < 0:
        raise ValueError(f"id {customer_id}: age must be >= 0")

    return customer_id


def validate_batch(
    records: Iterable[Mapping[str, object]],
    imported_ids: list[object] | None = None,
) -> list[object]:
    """Validate all customer records and raise one ExceptionGroup on any failures."""
    valid_ids: list[object] = imported_ids if imported_ids is not None else []
    errors: list[Exception] = []

    for record in records:
        try:
            valid_ids.append(validate_customer(record))
        except (ValueError, KeyError) as exc:
            errors.append(exc)

    if errors:
        raise ExceptionGroup("customer import validation failed", errors)

    return valid_ids


def _format_messages(exc_group: ExceptionGroup[Exception]) -> list[str]:
    """Extract clean error messages from KeyError and ValueError instances."""
    return [str(exc.args[0]) if exc.args else str(exc) for exc in exc_group.exceptions]


def import_customers(
    records: Iterable[Mapping[str, object]],
) -> dict[str, list[object]]:
    """Import valid customer records and report grouped errors using except*."""
    imported_ids: list[object] = []
    value_errors: list[str] = []
    key_errors: list[str] = []

    try:
        validate_batch(records, imported_ids)
    except* ValueError as eg:
        value_errors = _format_messages(eg)
    except* KeyError as eg:
        key_errors = _format_messages(eg)

    print(f"imported ids: {imported_ids}")
    if value_errors:
        print(f"ValueError group: {value_errors}")
    if key_errors:
        print(f"KeyError group: {key_errors}")

    return {
        "imported_ids": imported_ids,
        "value_errors": list(value_errors),
        "key_errors": list(key_errors),
    }


def main() -> None:
    """Run the sample bulk customer import scenario."""
    records: list[dict[str, object]] = [
        {"id": 1, "age": 30},
        {"id": 2, "age": -5},
        {"id": 3},
        {"id": 4, "age": "x"},
    ]
    import_customers(records)


if __name__ == "__main__":
    main()
