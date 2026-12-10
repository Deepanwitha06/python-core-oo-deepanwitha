# Topic 12 – Unit Testing with pytest

## Overview

This topic covers writing fast, deterministic unit tests with `pytest`:
table-driven `@pytest.mark.parametrize` suites with `pytest.raises`, test
isolation via custom fixtures and `tmp_path`, and isolating external systems
with `unittest.mock.Mock`, `side_effect`, call assertions, and socket blocking.

## Learning Objectives

- Write table-driven tests and boundary checks using `@pytest.mark.parametrize`.
- Assert exception behavior cleanly with `pytest.raises`.
- Keep tests order-independent and isolated with custom fixtures and `tmp_path`.
- Test retry and failure paths deterministically with `unittest.mock.Mock` and `side_effect`.
- Block real network sockets in unit tests to prevent accidental external calls.

---

# Problem 1: Table-Driven Tests for a Coupon Engine

**Difficulty:** Easy

**Folder:** `t12-p01-coupon-validation`

## Industry Scenario

A retailer's coupon engine broke on Black Friday because nobody tested the
boundary where a flat discount exceeds the cart value.

## Problem Statement

Implement `apply_coupon(total, code)` (`SAVE10` gives 10 percent off, `FLAT200`
gives 200 off but never below zero, anything else raises `InvalidCouponError`).
Write a parametrized pytest suite.

---

# Problem 2: Fixtures and Temporary Files for a Sales Report

**Difficulty:** Intermediate

**Folder:** `t12-p02-sales-summary-csv`

## Industry Scenario

A reporting job writes daily CSV summaries. Tests that write into the real
reports folder polluted each other and failed randomly on CI.

## Problem Statement

Write `write_summary(sales, path)` that groups sales by region and writes a
sorted CSV. Test it with a `sales_data` fixture and the built-in `tmp_path`
fixture. Tests must pass in random order.

---

# Problem 3: Testing a Payment Service with a Mocked Gateway

**Difficulty:** Hard

**Folder:** `t12-p03-payment-service-mock`

## Industry Scenario

Tests that called the real payment sandbox were slow, flaky, and sometimes
created real charges. The team requires tests with no network at all.

## Problem Statement

`PaymentService(gateway).pay(amount, token)` returns `'PAID'` on success,
retries up to 3 times on `GatewayTimeout`, and returns `'FAILED'` afterwards.
Test it with `unittest.mock.Mock` and assert how the gateway was called. Block
sockets in tests.
