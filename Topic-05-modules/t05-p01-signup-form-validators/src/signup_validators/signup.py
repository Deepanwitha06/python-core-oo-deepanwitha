
"""
Module: signup.py
Purpose: Validate signup details using reusable validators.
"""

from signup_validators.validators import (
    is_valid_email,
    is_strong_password
)


def signup(email: str, password: str) -> dict:
    """
    Validate email and password and return signup results.
    """

    errors = []

    if not is_valid_email(email):
        errors.append("invalid_email")

    if not is_strong_password(password):
        errors.append("weak_password")

    return {
        "ok": len(errors) == 0,
        "errors": errors
    }


if __name__ == "__main__":
    print(signup("asha@x.com", "Passw0rd!"))
    print(signup("asha", "abc"))
