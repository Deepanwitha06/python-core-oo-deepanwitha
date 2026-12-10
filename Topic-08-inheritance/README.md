# Topic 8 – Inheritance

## Overview

This topic covers object-oriented inheritance in Python: reusing and specializing
behavior with `super()`, method overriding, cooperative multiple inheritance with
mixins and MRO, preferring composition over inheritance to avoid class explosion,
and the Template Method pattern.

## Learning Objectives

- Reuse base class initialization and behavior with `super()`.
- Override and extend parent methods cleanly without duplicating logic.
- Design cooperative mixins and reason about Python's Method Resolution Order (MRO).
- Recognize class explosion in inheritance hierarchies and refactor to composition.
- Implement fixed workflows with varying steps using the Template Method pattern.

---

# Problem 1: Vehicle Rental Pricing

**Difficulty:** Easy

**Folder:** `t08-p01-vehicle-rental-pricing`

## Industry Scenario

A rental company offers cars and bikes. Cars need mandatory insurance per day;
bikes do not.

## Problem Statement

Create base class `Vehicle(name, daily_rate)` with `rent_cost(days)`. Subclass
`Car` (adds insurance of 300 per day) and `Bike`. Car daily rate is 2000 and bike
daily rate is 500.

---

# Problem 2: Payroll for Engineers and Managers

**Difficulty:** Intermediate

**Folder:** `t08-p02-payroll-engineers-managers`

## Industry Scenario

Payroll treats engineers (performance bonus) and managers (team allowance of
Rs. 2,000 per direct report) differently, but both share common employee data.

## Problem Statement

Create `Employee(name, base_salary)` with `monthly_pay()`. Subclass
`Engineer(bonus_pct)` and `Manager(team_size)`. Use `super().__init__` and
extend, not duplicate, the parent logic.

---

# Problem 3: Audit, Timestamp and Soft-Delete Mixins for Hospital Billing

**Difficulty:** Hard

**Folder:** `t08-p03-audit-timestamp-soft-delete-mixins`

## Industry Scenario

Compliance requires every hospital invoice to be stamped with creation time,
audited on save, and soft-deleted instead of permanently removed. Several models
need the same behaviors.

## Problem Statement

Build cooperative mixins `TimestampMixin`, `AuditMixin`, `SoftDeleteMixin`, and
a `Base` model. Create `Invoice(AuditMixin, TimestampMixin, SoftDeleteMixin, Base)`.
Each `save()` calls `super().save()`. Print the method resolution order and the
order in which each step runs.

---

# Problem 4: Escaping Class Explosion: Alerts via Composition

**Difficulty:** Hard

**Folder:** `t08-p04-escaping-class-explosion`

## Industry Scenario

An alerting system grew classes `EmailAlert`, `SmsAlert`, `UrgentEmailAlert`,
`UrgentSmsAlert`, `UrgentSlackAlert`... Each new channel or priority doubles
the class count.

## Problem Statement

First implement the inheritance version (at least 6 classes). Then refactor to
composition: `Alert(channel, priority)` where `channel` and `priority` are
separate objects. Show that the same tests pass for both and write a short note
on the trade-off.

---

# Problem 5: Insurance Premium Engine with Template Method

**Difficulty:** Hard

**Folder:** `t08-p05-insurance-premium-engine`

## Industry Scenario

An insurer sells health and motor policies. Both follow the same premium
workflow (base premium, risk loading, discounts, final amount), but each step
differs by product.

## Problem Statement

Create abstract `Policy` with a concrete `premium()` that calls `base_premium()`,
`risk_loading()`, and `discounts()`. Implement `HealthPolicy` (base 1 percent of
sum insured, age 40 and above loads 20 percent of base, smoker loads 30 percent
of base) and `MotorPolicy` (base 3 percent of IDV, minus no-claim bonus
percentage).
