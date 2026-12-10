# Banking Package – Circular Import Solutions

## Problem

The banking package initially had a circular dependency:

- accounts.py imported Transaction from transactions.py.
- transactions.py imported Account from accounts.py.

This caused an ImportError because one module was only partially initialized.

## Fix A – Shared Types

Extracted Account and Transaction into types.py.

Both accounts.py and transactions.py import the shared definitions.

Advantages:
- Clear dependency direction.
- Shared domain types have one source of truth.
- Easier to maintain as the application grows.

## Fix B – TYPE_CHECKING

Used typing.TYPE_CHECKING and string annotations.

Type-only imports are available to mypy but are not executed at runtime.

Advantages:
- Keeps classes in their respective modules.
- Avoids runtime imports used only for annotations.
- Useful for type-hint-only dependencies.

## Preferred Solution

I prefer Fix A for this banking package.

Account and Transaction are shared domain types used by multiple modules.
Extracting them into types.py gives the package a clearer dependency structure.

Fix B is also useful when modules need to refer to each other's types
without requiring runtime imports.

## Verification

- Reproduced the original circular import.
- Verified Fix A imports successfully.
- Verified Fix B imports successfully.
- Ran mypy to check both implementations.