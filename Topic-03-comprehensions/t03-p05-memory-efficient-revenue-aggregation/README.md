# T03-P05: Memory-Efficient Revenue Aggregation

## Problem Description

A finance application processes one million order records.

The program calculates total revenue for order amounts greater than 1000 using:

1. List comprehension
2. Generator expression

It also compares peak memory consumption using tracemalloc.

## Sample Input

```python
n = 1_000_000
amount = i % 2000
```

## Sample Output

```text
Total revenue: 749250000
List comprehension peak memory: Machine-dependent
Generator expression peak memory: Significantly lower
```

## Logic

1. Generate one million order amounts using modulo.
2. Filter amounts greater than 1000.
3. Use list comprehension to calculate the first total.
4. Use generator expression to calculate the second total.
5. Start tracemalloc before each calculation.
6. Capture peak memory using get_traced_memory().
7. Convert memory from bytes to megabytes.
8. Calculate the memory difference.

## Concepts Practiced

- List comprehension
- Generator expression
- Lazy evaluation
- sum()
- tracemalloc
- Memory profiling
- Memory optimization

## Learning Outcome

Learned how generator expressions reduce memory consumption when processing large datasets without storing all filtered values in memory.
