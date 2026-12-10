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

---

# Problem 3: Consistent API Error Responses

**Difficulty:** Hard

**Folder:** `t11-p03-api-error-responses`

## Industry Scenario

A public API leaked database error text to clients and returned different error
shapes from different endpoints. The platform team wants one error contract.

## Problem Statement

Create `AppError` with subclasses `UserNotFound` (404) and `ServiceUnavailable`
(503). Write `to_response(exc) -> (status, body)`. Wrap a low-level
`TimeoutError` using `raise ServiceUnavailable(...) from exc` and log the
original cause, but never expose it in the body. Unknown exceptions return a
generic 500.

---

# Problem 4: Bulk Customer Import with ExceptionGroup

**Difficulty:** Hard

**Folder:** `t11-p04-bulk-import-exception-group`

## Industry Scenario

A CRM imports thousands of customer records. Users want one report listing
every problem, grouped by type, instead of failing on the first bad record.

## Problem Statement

Validate each record, collect the errors, and raise one `ExceptionGroup` at the
end. Handle them with `except*` clauses for `ValueError` and `KeyError`.
Requires Python 3.11 or newer.

---

# Problem 5: Order Fulfillment with Rollback of Completed Steps

**Difficulty:** Hard

**Folder:** `t11-p05-order-fulfillment-saga`

## Industry Scenario

Fulfilling an order reserves stock, charges the card, and creates a shipment.
If shipment creation fails, the customer must be refunded and the stock released.

## Problem Statement

Implement a Saga runner. Each step has an `action` and a `compensate`. On
failure, run the compensations of the completed steps in reverse order,
recording a log. Compensation failures are logged and do not stop the others.
