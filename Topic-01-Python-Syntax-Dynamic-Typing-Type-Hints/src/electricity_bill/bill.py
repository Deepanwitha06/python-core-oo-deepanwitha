"""
Project: Electricity Bill by Tariff Slabs

Problem:
Calculate electricity charges based on progressive
tariff slabs and add a fixed monthly charge.

Concepts:
- User input
- Type conversion
- if/elif/else
- Arithmetic operators
- Input validation
- f-strings
"""


def calculate_bill(units):

    if units < 0:
        raise ValueError("Units consumed cannot be negative")

    fixed_charge = 50.00

    if units <= 100:
        energy_charge = 0.00

    elif units <= 200:
        energy_charge = (units - 100) * 2.50

    else:
        energy_charge = (
            (100 * 2.50) +
            ((units - 200) * 4.00)
        )

    total_payable = energy_charge + fixed_charge

    return energy_charge, fixed_charge, total_payable


if __name__ == "__main__":

    try:
        units = int(input("Units consumed: "))

        energy, fixed, total = calculate_bill(units)

        print(f"Units: {units}")
        print(f"Energy charge: {energy:.2f}")
        print(f"Fixed charge: {fixed:.2f}")
        print(f"Total payable: {total:.2f}")

    except ValueError as error:
        print(f"Invalid input: {error}")
