"""
Bank transaction operations.
"""

from bank.types import Account, Transaction


def create_transaction(account: Account, amount: float) -> Transaction:
    transaction = Transaction(account=account, amount=amount)
    account.transactions.append(transaction)
    return transaction