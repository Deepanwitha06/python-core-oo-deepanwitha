"""
Bank account operations.
"""

from bank.types import Account, Transaction


def create_account(account_number: str) -> Account:
    return Account(account_number=account_number)


def add_transaction(account: Account, amount: float) -> Transaction:
    transaction = Transaction(account=account, amount=amount)
    account.transactions.append(transaction)
    return transaction