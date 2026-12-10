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
