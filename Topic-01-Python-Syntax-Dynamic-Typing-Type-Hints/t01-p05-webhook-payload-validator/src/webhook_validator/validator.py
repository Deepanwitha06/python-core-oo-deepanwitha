"""
Problem: Webhook Payload Validator Using Type Hints

Purpose:
Validate payment webhook dictionaries using a TypedDict schema.

Concepts:
- TypedDict
- Literal
- NotRequired
- get_type_hints()
- get_origin()
- get_args()
"""

from typing import (
    TypedDict,
    Literal,
    NotRequired,
    get_type_hints,
    get_origin,
    get_args
)


# Define the payment event schema
class PaymentEvent(TypedDict):
    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def get_expected_name(expected_type: object) -> str:
    """Return a readable name for an expected type."""

    origin = get_origin(expected_type)
    args = get_args(expected_type)

    if origin is Literal:
        return "one of " + ", ".join(str(value) for value in args)

    if origin is dict:
        key_type, value_type = args
        return (
            f"dict[{get_expected_name(key_type)}, "
            f"{get_expected_name(value_type)}]"
        )

    if isinstance(expected_type, type):
        return expected_type.__name__

    return str(expected_type)


def matches_type(value: object, expected_type: object) -> bool:
    """Check whether a value matches its expected type."""

    origin = get_origin(expected_type)
    args = get_args(expected_type)

    # Handle Literal values
    if origin is Literal:
        return value in args

    # Handle dictionaries such as dict[str, str]
    if origin is dict:
        if not isinstance(value, dict):
            return False

        key_type, value_type = args

        return all(
            matches_type(key, key_type)
            and matches_type(item, value_type)
            for key, item in value.items()
        )

    # Handle ordinary types
    if isinstance(expected_type, type):
        # bool is a subclass of int, but should not count as an integer here.
        if expected_type is int:
            return isinstance(value, int) and not isinstance(value, bool)

        return isinstance(value, expected_type)

    return False


def validate(payload: dict, schema: type) -> list[str]:
    """Validate a dictionary using the supplied TypedDict schema."""

    errors = []

    # Get all field annotations from the schema
    hints = get_type_hints(schema)

    # Identify required and optional fields
    required_fields = schema.__required_keys__
    allowed_fields = set(hints)

    # Check for missing required fields
    for field in required_fields:
        if field not in payload:
            errors.append(f"{field}: required field is missing")

    # Check for unexpected fields
    for field in payload:
        if field not in allowed_fields:
            errors.append(f"{field}: unexpected field")

    # Validate each supplied field
    for field, value in payload.items():

        if field not in hints:
            continue

        expected_type = hints[field]

        if not matches_type(value, expected_type):
            expected_name = get_expected_name(expected_type)
            actual_name = type(value).__name__

            errors.append(
                f"{field}: expected {expected_name}, got {actual_name}"
            )

    return errors


if __name__ == "__main__":

    sample_payload = {
        "event_id": 123,
        "amount": "500",
        "currency": "EUR"
    }

    result = validate(sample_payload, PaymentEvent)

    print("Validation Errors:")
    print(result)
