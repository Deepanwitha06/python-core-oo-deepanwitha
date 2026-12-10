# Topic 11 – Exception Handling

## Overview

This topic covers deliberate exception handling in Python: `try/except/else`
flows, guaranteed cleanup with `with` and `try/finally`, exception hierarchies
with chaining (`raise ... from exc`), aggregating batch errors with
`ExceptionGroup` and `except*` (Python 3.11+), and compensating rollback in
Saga workflows.

## Learning Objectives

- Catch specific exceptions instead of using bare `except` clauses.
- Guarantee resource cleanup on success or failure using `with` and `try/finally`.
- Design API exception hierarchies with `raise ... from` without leaking internals.
- Collect and handle grouped batch validation failures with `ExceptionGroup` and `except*`.
- Implement reverse-order compensation rollbacks for multi-step workflows.

---

# Problem 1: ATM Withdrawal Flow

**Difficulty:** Easy

**Folder:** `t11-p01-atm-withdrawal`

## Industry Scenario

An ATM must not crash when a customer types letters instead of an amount or
asks for more than the balance.

## Problem Statement

Write `atm_withdraw(balance, user_input)` using `try/except/else`. Handle
non-numeric input and insufficient funds with friendly messages.

---

# Problem 2: Safe CSV Upload Processing with Clean-up

**Difficulty:** Intermediate

**Folder:** `t11-p02-safe-csv-upload`

## Industry Scenario

Finance uploads CSV files of payments. One bad row must not stop the others,
and the file must always be closed and a temporary lock removed, even on failure.

## Problem Statement

Process a file where each row has `id,amount`. Collect row-level failures as
`(line_number, message)` and keep going. Use `with` and `try/finally` to
guarantee clean-up. Define `InvalidAmountError`.
