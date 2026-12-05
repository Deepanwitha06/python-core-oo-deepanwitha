# T03-P01: In-Stock Product Listing

## Description

A Python program that filters products based on their available stock quantity and displays only products that are currently in stock.

## Features

- Stores product names and quantities using a dictionary.
- Filters products with a quantity greater than zero.
- Displays only available products.

## Logic Used

1. Create a dictionary containing product names and stock quantities.
2. Iterate through the dictionary using `.items()`.
3. Apply a condition to select products with quantity greater than zero.
4. Store the selected products in a new dictionary using dictionary comprehension.
5. Display the filtered products.

## Concepts Used

- Python dictionaries
- Dictionary comprehension
- Conditional filtering
- Functions
- Dictionary `.items()` method

## Output

```text
In-Stock Products:
Laptop: 10
Keyboard: 5
Headphones: 8
```

## Learning Outcome

Learned how to use dictionary comprehension with conditional filtering to efficiently extract in-stock products from a collection.
