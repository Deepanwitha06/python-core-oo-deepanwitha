""" Program: Forex Currency Converter

Description:
Converts an amount from one currency to another
using exchange rates and applies an optional
percentage deduction.

Concepts: Functions, default parameters,
          keyword-only parameters, dictionaries,
          return values, and round().
"""


def convert(amount, from_cur='USD', to_cur='INR',
            rates=None, *, fee_pct=0.0):

    # Default exchange rate table.
    if rates is None:
        rates = {
            "USD": {
                "INR": 83.0
            }
        }

    # Retrieve the exchange rate.
    exchange_rate = rates[from_cur][to_cur]

    # Convert the amount.
    converted_amount = amount * exchange_rate

    # Calculate and deduct the optional fee.
    fee = converted_amount * fee_pct / 100
    final_amount = converted_amount - fee

    # Return the amount rounded to two decimal places.
    return round(final_amount, 2)


# Default conversion.
print(f"{convert(100):.2f}")

# Conversion with percentage deduction.
print(f"{convert(100, fee_pct=1.5):.2f}")