# Topic 7 – OO Python: Class and Object

## Overview

This topic focuses on modeling real-world entities with Python classes and objects,
covering encapsulation, properties, class vs instance state, factory methods,
custom exceptions, and special (dunder) methods.

## Learning Objectives

- Model domain state and invariants inside classes.
- Protect internal state with properties and input validation.
- Distinguish user-facing (`__str__`) and developer-facing (`__repr__`) representations.
- Share configuration with class attributes while isolating per-instance state.
- Use `@classmethod` factories and `@staticmethod` helpers.
- Build stateful objects with custom exceptions.
- Implement immutable value objects with operator overloading and hashing.

---

# Problem 1: Savings Account Basics

**Difficulty:** Easy

**Folder:** `t07-p01-savings-account-basics`

## Industry Scenario

A retail bank's mobile app needs an account object that tracks balance and refuses
withdrawals larger than the balance.

## Problem Statement

Create class `Account` with `owner`, `balance`, `deposit(amount)`, and
`withdraw(amount)`. Reject non-positive amounts and overdrafts with `ValueError`.

---

# Problem 2: Employee Directory Record

**Difficulty:** Easy

**Folder:** `t07-p02-employee-directory-record`

## Industry Scenario

An HR directory prints employees in lists and logs. Developers need readable output
for users and unambiguous output for debugging.

## Problem Statement

Create `Employee(emp_id, name, dept, salary)` with `__str__` (for humans) and
`__repr__` (for developers).

---

# Problem 3: Shopping Cart with Shared Tax Configuration

**Difficulty:** Intermediate

**Folder:** `t07-p03-shopping-cart-with-shared-tax`

## Industry Scenario

A retailer applies one GST rate to all carts. When the government changes the rate,
it must be changed in one place only.

## Problem Statement

Create `Cart` with a class attribute `TAX_RATE = 0.18`, instance list of items,
`add_item(name, price, qty)`, a `@classmethod from_items(items)` constructor, and
a `@staticmethod format_money(value)`. Provide `subtotal`, `tax`, and `total` as
properties.

---

# Problem 4: Parking Lot Management

**Difficulty:** Intermediate

**Folder:** `t07-p04-parking-lot-management`

## Industry Scenario

A mall parking system issues tickets, tracks free slots, and charges Rs. 30 per
hour when a car leaves.

## Problem Statement

Create `ParkingLot(capacity)` with `park(plate) -> ticket_id`,
`leave(ticket_id, hours) -> fee`, and read-only property `available_slots`. A full
lot raises `LotFullError`; an unknown ticket raises `InvalidTicketError`. Ticket
IDs increase from 1.

---

# Problem 5: Money Value Object for a Billing System

**Difficulty:** Hard

**Folder:** `t07-p05-money-value-object`

## Industry Scenario

A billing platform lost money because amounts in different currencies were added
together as plain numbers. The fix is a `Money` type that refuses invalid
arithmetic.

## Problem Statement

Implement `Money(amount: Decimal, currency: str)` with `__add__`, `__sub__`,
`__mul__` (by `int`), `__eq__`, `__lt__`, `__hash__`, and `__repr__`. Adding
different currencies raises `CurrencyMismatchError`. The object must be immutable
and usable in sets and as dict keys.
