"""Program: Multi-Warehouse Stock Consolidation

Description:
Combines stock quantities from two warehouses and identifies
products whose total stock is at or below the reorder level.

Concepts: Dictionary, loops, get(), list comprehension and sorted()."""

wh_a = {'SKU1': 10, 'SKU2': 0, 'SKU3': 5}
wh_b = {'SKU1': 4, 'SKU3': 2, 'SKU4': 9}
reorder_level = 7

def stock_consolidation(wh_a, wh_b, reorder_level):
    merged = {}

    # Copy the stock quantities from the first warehouse.
    for sku, quantity in wh_a.items():
        merged[sku] = quantity

    # Add the second warehouse quantities to the existing stock.
    for sku, quantity in wh_b.items():
        merged[sku] = merged.get(sku, 0) + quantity

    # Identify and sort products with low stock.
    low_stock = sorted([
        sku
        for sku, quantity in merged.items()
        if quantity <= reorder_level
    ])

    return merged, low_stock

merged, low_stock = stock_consolidation(wh_a, wh_b, reorder_level)
print("merged =", merged)
print("low_stock =", low_stock)
