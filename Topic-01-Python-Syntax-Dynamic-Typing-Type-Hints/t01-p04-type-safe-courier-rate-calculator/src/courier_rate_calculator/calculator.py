
from decimal import Decimal
from typing import Literal


def ship_cost(
    service: Literal["standard", "express"],
    weight_kg: float,
    zone: Literal["local", "national"],
    insured: bool = False
) -> Decimal:

    if weight_kg < 0:
        raise ValueError("Weight cannot be negative")

    # Determine base charge and per-kg rate
    if service == "standard":
        base_charge = Decimal("40")
        rate_per_kg = Decimal("12")

    else:
        base_charge = Decimal("90")
        rate_per_kg = Decimal("20")

    # Calculate initial shipping cost
    cost = base_charge + Decimal(str(weight_kg)) * rate_per_kg

    # Apply national zone multiplier
    if zone == "national":
        cost *= Decimal("1.5")

    # Add insurance charge
    if insured:
        cost *= Decimal("1.02")

    return cost.quantize(Decimal("0.01"))


if __name__ == "__main__":

    result = ship_cost(
        "express",
        2.5,
        "national",
        insured=True
    )

    print("Shipping Cost:", result)
