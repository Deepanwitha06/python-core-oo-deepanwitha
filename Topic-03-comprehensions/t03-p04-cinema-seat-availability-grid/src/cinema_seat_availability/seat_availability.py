"""
Program: Cinema Seat Availability Grid

Description:
Identifies free cinema seats and calculates
row-wise and column-wise occupancy percentages.

Concepts: Nested comprehensions, enumerate(),
          zip(), sum(), and round().
"""

grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0]
]


def analyze_seats(grid):
    # Generate labels for all free seats.
    free = [
        f"{chr(65 + i)}{j + 1}"
        for i, row in enumerate(grid)
        for j, seat in enumerate(row)
        if seat == 0
    ]

    # Calculate occupancy percentage for each row.
    row_occupancy = [
        round(sum(row) / len(row) * 100, 1)
        for row in grid
    ]

    # Transpose rows into columns and calculate occupancy.
    column_occupancy = [
        round(sum(column) / len(column) * 100, 1)
        for column in zip(*grid)
    ]

    return free, row_occupancy, column_occupancy


free, row_occupancy, column_occupancy = analyze_seats(grid)

print("Free Seats:", free)
print("Row Occupancy:", row_occupancy)
print("Column Occupancy:", column_occupancy)
