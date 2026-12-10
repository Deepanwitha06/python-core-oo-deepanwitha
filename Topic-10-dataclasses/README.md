# Topic 10 – Dataclasses

## Overview

This topic covers Python's `@dataclass` decorator for building concise,
type-annotated data-holding classes with immutability (`frozen=True`), safe
mutable defaults (`field(default_factory=...)`), validation (`__post_init__`),
serialization (`asdict`, `fields`, `replace`), and memory-efficient event
modeling (`slots=True`, `kw_only=True`).

## Learning Objectives

- Define immutable records with `@dataclass(frozen=True)`.
- Avoid the mutable default trap using `field(default_factory=list)`.
- Enforce domain invariants inside `__post_init__`.
- Safely load, update, and serialize configs with `fields`, `asdict`, and `replace`.
- Build round-trip event-sourcing models with `frozen`, `slots`, and `kw_only`.

---

# Problem 1: Retail Product Catalog Records

**Difficulty:** Easy

**Folder:** `t10-p01-frozen-product-dataclass`

## Industry Scenario

A retail catalog service handles thousands of product records. They must never
be modified after loading and must be sortable by price.

## Problem Statement

Create `@dataclass(frozen=True) Product(sku, name, price)`. Sort a list by
price. Show that assigning to a field raises `FrozenInstanceError`.

---

# Problem 2: Patient Record with Safe Defaults

**Difficulty:** Easy

**Folder:** `t10-p02-patient-default-factory`

## Industry Scenario

A clinic system once showed one patient's allergies on another patient's chart,
because a list was shared as a default value.

## Problem Statement

Create `Patient(name, age, allergies)` as a dataclass where `allergies` defaults
to an empty list using `field(default_factory=list)`. Prove that two patients
do not share the list.

---

# Problem 3: Order with Validated Line Items

**Difficulty:** Intermediate

**Folder:** `t10-p03-line-item-order-validation`

## Industry Scenario

An order service must reject impossible data, such as zero quantities, before
it reaches the payment system.

## Problem Statement

Create `LineItem(sku, qty, unit_price)` and `Order(order_id, items)`
dataclasses. `__post_init__` validates that `qty` is positive and the price is
not negative. `Order.total` is a computed property.

---

# Problem 4: Application Configuration Loader

**Difficulty:** Intermediate

**Folder:** `t10-p04-config-dataclass`

## Industry Scenario

A service loads its configuration from JSON delivered by a config server. Extra
unknown keys appear after upgrades and must not crash the service.

## Problem Statement

Create `Config(host='localhost', port=8080, debug=False, tags=[])` as a
dataclass. Implement `Config.from_dict` that ignores unknown keys (logging a
warning), `to_json()` using `asdict`, and a copy with changed fields using
`dataclasses.replace`.

---

# Problem 5: Event-Sourced Account with Typed Events

**Difficulty:** Hard

**Folder:** `t10-p05-event-dataclasses-replay`

## Industry Scenario

A bank stores every account change as an immutable event so that auditors can
replay history. Events are serialized to JSON for the event store and rebuilt
later.

## Problem Statement

Create frozen, slotted, keyword-only dataclasses `Deposited` and `Withdrawn`.
Write `to_dict` and `from_dict` using a type registry, and `replay(events) -> int`
that derives the balance. Unknown event types raise `UnknownEventError`.
