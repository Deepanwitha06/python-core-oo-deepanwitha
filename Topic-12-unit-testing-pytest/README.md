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
