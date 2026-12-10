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
