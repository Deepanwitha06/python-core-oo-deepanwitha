
"""
Module: validators.py
Purpose: Reusable email and password validation functions.
"""

import re


def is_valid_email(text: str) -> bool:
    """
    Check whether the given email address has a valid format.
    """
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(pattern, text))


def is_strong_password(text: str) -> bool:
    """
    Check whether the password satisfies all strength requirements.

    Requirements:
    1. At least 8 characters.
    2. At least one uppercase letter.
    3. At least one digit.
    4. At least one symbol.
    """

    has_minimum_length = len(text) >= 8
    has_uppercase = any(char.isupper() for char in text)
    has_digit = any(char.isdigit() for char in text)
    has_symbol = any(
        not char.isalnum() and not char.isspace()
        for char in text
    )

    return (
        has_minimum_length
        and has_uppercase
        and has_digit
        and has_symbol
    )
