"""
Shared domain types for the banking package.
"""

from dataclasses import dataclass, field


@dataclass
class Account:
    account_number: str
    transactions: list["Transaction"] = field(default_factory=list)


@dataclass
class Transaction:
    account: Account
    amount: float