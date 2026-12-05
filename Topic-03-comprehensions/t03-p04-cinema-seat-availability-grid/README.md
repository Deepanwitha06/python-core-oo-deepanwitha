# T03-P04: Cinema Seat Availability Grid

## Problem Description

A cinema ticketing platform stores seat availability in a 2D list.

- 1 represents a booked seat.
- 0 represents a free seat.

The program identifies free seats and calculates row-wise and column-wise occupancy percentages.

## Sample Input

```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0]
]
```

## Sample Output

```python
free = ['A2', 'B1', 'B2', 'C3']
row_occupancy = [66.7, 33.3, 66.7]
column_occupancy = [66.7, 33.3, 66.7]
```

## Logic

1. Iterate through the 2D grid using nested comprehension.
2. Generate seat labels using row letters and seat numbers.
3. Filter seats whose value is 0.
4. Calculate row occupancy using sum() and len().
5. Use zip(\*grid) to transpose rows into columns.
6. Calculate column occupancy percentages.
7. Round percentages to one decimal place.

## Concepts Practiced

- Nested list comprehension
- enumerate()
- zip() and unpacking
- 2D list processing
- sum() and len()
- round()

## Learning Outcome

Learned to process 2D data using nested comprehensions and calculate row-wise and column-wise occupancy percentages.
