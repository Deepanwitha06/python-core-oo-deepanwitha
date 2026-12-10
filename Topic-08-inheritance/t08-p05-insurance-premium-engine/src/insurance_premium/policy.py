"""Insurance premium calculation using the Template Method pattern."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Policy(ABC):
    """Abstract insurance policy defining the fixed premium workflow."""

    def premium(self) -> float:
        """Compute final premium via base, risk loading, and discounts steps."""
        base = self.base_premium()
        loading = self.risk_loading()
        discount = self.discounts()
        return round(base + loading - discount, 2)

    @abstractmethod
    def base_premium(self) -> float:
        """Return the base premium before loadings or discounts."""

    @abstractmethod
    def risk_loading(self) -> float:
        """Return additional risk surcharge."""

    @abstractmethod
    def discounts(self) -> float:
        """Return total eligible discount amount."""


class HealthPolicy(Policy):
    """Health insurance policy with age and smoker risk loadings."""

    def __init__(self, age: int, sum_insured: float, smoker: bool = False) -> None:
        """Initialize a health policy with validated applicant attributes."""
        if isinstance(age, bool) or age <= 0:
            raise ValueError("Age must be a positive integer")
        if isinstance(sum_insured, bool) or sum_insured <= 0:
            raise ValueError("Sum insured must be positive")
        if not isinstance(smoker, bool):
            raise TypeError("smoker must be a boolean")
        self.age = age
        self.sum_insured = sum_insured
        self.smoker = smoker

    def base_premium(self) -> float:
        """Return 1% of the sum insured."""
        return self.sum_insured * 0.01

    def risk_loading(self) -> float:
        """Add 20% of base for age >= 40 and 30% of base for smokers."""
        base = self.base_premium()
        loading = 0.0
        if self.age >= 40:
            loading += base * 0.20
        if self.smoker:
            loading += base * 0.30
        return loading

    def discounts(self) -> float:
        """Return zero discount for standard health policies."""
        return 0.0


class MotorPolicy(Policy):
    """Motor insurance policy with a no-claim bonus discount."""

    def __init__(self, idv: float, ncb_pct: float = 0.0) -> None:
        """Initialize a motor policy with IDV and no-claim bonus percentage."""
        if isinstance(idv, bool) or idv <= 0:
            raise ValueError("IDV must be positive")
        if isinstance(ncb_pct, bool) or not 0 <= ncb_pct <= 100:
            raise ValueError("NCB percentage must be between 0 and 100")
        self.idv = idv
        self.ncb_pct = ncb_pct

    def base_premium(self) -> float:
        """Return 3% of the insured declared value (IDV)."""
        return self.idv * 0.03

    def risk_loading(self) -> float:
        """Return zero additional risk loading for motor policies."""
        return 0.0

    def discounts(self) -> float:
        """Return the no-claim bonus discount on the base premium."""
        return self.base_premium() * (self.ncb_pct / 100)


def main() -> None:
    """Run the sample insurance premium engine scenario."""
    print(HealthPolicy(age=45, sum_insured=500000, smoker=True).premium())
    print(MotorPolicy(idv=600000, ncb_pct=20).premium())


if __name__ == "__main__":
    main()
