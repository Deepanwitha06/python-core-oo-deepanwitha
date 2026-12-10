# Topic 9 – Polymorphism

## Overview

This topic explores polymorphism in Python: programming against shared interfaces
via method overriding, duck typing with protocols, abstract base classes with
factories, the Strategy pattern, and extensible decorator-based registries.

## Learning Objectives

- Write polymorphic functions against a common base interface without type checks.
- Apply duck typing and structural protocols to keep callers open for extension.
- Enforce contracts with `abc.ABC` and decouple creation via factory functions.
- Compose dynamic business rules cleanly with the Strategy pattern.
- Build extensible plugin registries with decorator registration.

---

# Problem 1: Flooring Cost Estimator for Mixed Room Shapes

**Difficulty:** Easy

**Folder:** `t09-p01-flooring-cost-estimator`

## Industry Scenario

An interior-design firm estimates tiling cost for rooms shaped as rectangles,
circles (round alcoves), and triangles (corner nooks).

## Problem Statement

Create `Shape` with `area()` and subclasses `Rectangle`, `Circle`, and
`Triangle`. Write `estimate_cost(shapes, rate_per_sqm)` that works for any shape
without checking its type.

---

# Problem 2: Checkout with Card, UPI and Wallet

**Difficulty:** Intermediate

**Folder:** `t09-p02-checkout-card-upi-wallet`

## Industry Scenario

A checkout page supports several payment methods, each with its own fee and
rules. The checkout code must not change when a new method is added.

## Problem Statement

Implement `CardPayment` (2 percent fee), `UpiPayment` (no fee), and
`WalletPayment` (deducts from a wallet balance), each with `pay(amount) -> str`.
Write `checkout(methods, amount)` using duck typing only.

---

# Problem 3: Report Exporters Using ABC and a Factory

**Difficulty:** Hard

**Folder:** `t09-p03-report-exporters-abc-factory`

## Industry Scenario

A reporting service exports the same data as CSV, JSON, or HTML depending on
what the client asks for. New formats are requested every quarter.

## Problem Statement

Define abstract `Exporter` with `export(rows) -> str`, and implementations
`CsvExporter`, `JsonExporter`, and `HtmlExporter`. Write `get_exporter(extension)`
that returns the right object; unsupported extensions raise
`UnsupportedFormatError`. Instantiating `Exporter` itself must fail.

---

# Problem 4: Airline Dynamic Pricing Strategies

**Difficulty:** Hard

**Folder:** `t09-p04-airline-dynamic-pricing`

## Industry Scenario

An airline adjusts fares with several rules at once: last-minute surcharge,
early-bird discount, festival season markup, and loyalty-tier discount. Business
teams add or retire rules every month.

## Problem Statement

Implement a `PricingStrategy` interface and strategies `LastMinute` (plus 40
percent when departure is within 7 days), `EarlyBird` (minus 15 percent when
more than 60 days away), and `Loyalty` (Gold minus 5 percent).
`price(base, context, strategies)` applies applicable strategies in order.

---

# Problem 5: Multi-Country Tax Calculators

**Difficulty:** Hard

**Folder:** `t09-p05-multi-country-tax-calculators`

## Industry Scenario

A global SaaS company charges GST (18 percent) in India, VAT (5 percent) in the
UAE, and state sales tax in the US (California 7.25 percent). A new country is
added every few months.

## Problem Statement

Create `TaxPolicy` implementations and a registry decorator `@register('IN')`.
Write `tax_for(region, amount: Money) -> Money` using your `Money` class from
7.5. Unknown regions raise `UnknownRegionError`.
