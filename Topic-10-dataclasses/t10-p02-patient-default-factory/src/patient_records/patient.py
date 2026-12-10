"""Patient record dataclass using field(default_factory=list)."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Patient:
    """Represent a clinic patient record with an isolated allergies list."""

    name: str
    age: int
    allergies: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Validate patient name and age."""
        if not self.name or not self.name.strip():
            raise ValueError("Patient name must not be empty")
        if isinstance(self.age, bool) or self.age < 0:
            raise ValueError("Age must be a non-negative integer")


def main() -> None:
    """Run the sample patient chart isolation scenario."""
    p1 = Patient("Asha", 34)
    p1.allergies.append("penicillin")
    p2 = Patient("Ravi", 41)
    print(p1)
    print(p2.allergies)


if __name__ == "__main__":
    main()
