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
