"""
Program: In-Stock Product Listing

Description:
Filters products that are currently in stock
and displays their names and available quantities.

Concepts: Dictionary comprehension and conditional filtering.
"""

products = {
    "Laptop": 10,
    "Mouse": 0,
    "Keyboard": 5,
    "Monitor": 0,
    "Headphones": 8
}


def get_in_stock_products(products):
    # Select products whose quantity is greater than zero.
    in_stock = {
        product: quantity
        for product, quantity in products.items()
        if quantity > 0
    }

    return in_stock


result = get_in_stock_products(products)

print("In-Stock Products:")
for product, quantity in result.items():
    print(f"{product}: {quantity}")
