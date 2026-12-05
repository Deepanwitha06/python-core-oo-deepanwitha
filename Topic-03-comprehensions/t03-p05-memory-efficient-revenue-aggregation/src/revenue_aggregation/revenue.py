"""
Program: Memory-Efficient Revenue Aggregation

Description:
Calculates total revenue for order amounts above 1000
using list comprehension and generator expression.
Measures peak memory consumption using tracemalloc.

Concepts: List comprehension, generator expression,
          lazy evaluation, sum(), and memory profiling.
"""

import tracemalloc

n = 1_000_000


def calculate_using_list(n):
    tracemalloc.start()

    # Generate and store all qualifying amounts.
    amounts = [
        i % 2000
        for i in range(n)
        if i % 2000 > 1000
    ]

    total = sum(amounts)

    # Measure peak memory consumption.
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak


def calculate_using_generator(n):
    tracemalloc.start()

    # Generate qualifying amounts one at a time.
    total = sum(
        i % 2000
        for i in range(n)
        if i % 2000 > 1000
    )

    # Measure peak memory consumption.
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return total, peak


# Calculate revenue using both approaches.
list_total, list_peak = calculate_using_list(n)
generator_total, generator_peak = calculate_using_generator(n)

# Convert bytes into megabytes.
list_memory = list_peak / (1024 * 1024)
generator_memory = generator_peak / (1024 * 1024)

print("Total revenue using list:", list_total)
print("Total revenue using generator:", generator_total)

print(f"List comprehension peak memory: {list_memory:.2f} MB")
print(f"Generator expression peak memory: {generator_memory:.4f} MB")

print(f"Memory difference: {list_memory - generator_memory:.2f} MB")
