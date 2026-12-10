
"""
Module: units.py
Purpose: Convert logistics distance and weight units.
"""

import sys


# Module-level conversion constants
KM_TO_MILES = 0.621371
KG_TO_LB = 2.20462


def km_to_miles(kilometers: float) -> float:
    """
    Convert kilometers into miles.
    """
    return kilometers * KM_TO_MILES


def kg_to_lb(kilograms: float) -> float:
    """
    Convert kilograms into pounds.
    """
    return kilograms * KG_TO_LB


def main() -> None:
    """
    Read command-line arguments and perform unit conversion.
    """

    if len(sys.argv) != 3:
        print("Usage: python -m logistics.units <value> <km|kg>")
        return

    try:
        value = float(sys.argv[1])
        unit = sys.argv[2].lower()

        if value < 0:
            print("Value cannot be negative.")
            return

        if unit == "km":
            result = km_to_miles(value)
            print(f"{result:.2f} miles")

        elif unit == "kg":
            result = kg_to_lb(value)
            print(f"{result:.2f} lb")

        else:
            print("Unsupported unit. Use km or kg.")

    except ValueError:
        print("Please enter a valid numeric value.")


if __name__ == "__main__":
    main()
