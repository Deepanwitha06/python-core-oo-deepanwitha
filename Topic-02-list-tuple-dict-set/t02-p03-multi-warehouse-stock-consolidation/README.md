# Multi-Warehouse Stock Consolidation

## Description

A Python program that combines inventory quantities from two warehouses and identifies products that have reached or fallen below the reorder level.

## Features

- Combines stock quantities using SKU as the key.
- Adds quantities when the same SKU exists in both warehouses.
- Retains products that exist in only one warehouse.
- Identifies products whose stock quantity is less than or equal to the reorder level.
- Sorts the low-stock SKU list alphabetically.

## Logic Used

1. Create an empty dictionary named `merged`.
2. Iterate through the first warehouse dictionary and copy its SKU and quantity pairs into `merged`.
3. Iterate through the second warehouse dictionary.
4. Use `get()` to retrieve the existing quantity for each SKU. If the SKU does not exist, use `0` as the default.
5. Add the second warehouse quantity to the existing quantity.
6. Use list comprehension to identify SKUs whose consolidated quantity is less than or equal to the reorder level.
7. Use `sorted()` to arrange the low-stock SKUs alphabetically.
8. Return the consolidated dictionary and low-stock list.

## Concepts Used

- Dictionaries
- Dictionary iteration using `items()`
- `get()` method
- Dictionary updates
- List comprehension
- `sorted()`

## Output

Displays the consolidated stock dictionary and the sorted list of low-stock products.

## Learning Outcome

Understanding dictionary operations for inventory management and stock consolidation.
