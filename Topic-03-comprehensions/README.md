# Topic 03: Python Comprehensions

## Overview

This topic focuses on Python comprehensions, which provide a concise and readable way to create collections by iterating over existing data.

It covers list comprehensions, dictionary comprehensions, set comprehensions, nested comprehensions, and generator expressions.

The exercises use real-world industry scenarios involving inventory management, employee salary processing, server log analysis, cinema seat management, and financial data processing.

## Problem Statements

| Problem | Title                                     | Difficulty   |
| ------- | ----------------------------------------- | ------------ |
| T03-P01 | In-Stock Product Listing                  | Easy         |
| T03-P02 | Department-wise Salary Revision           | Easy         |
| T03-P03 | Suspicious IP Extraction from Server Logs | Intermediate |
| T03-P04 | Cinema Seat Availability Grid             | Intermediate |
| T03-P05 | Memory-Efficient Revenue Aggregation      | Hard         |

---

## T03-P01: In-Stock Product Listing

### Industry Scenario

An e-commerce platform needs to identify products that are currently available in its inventory.

### Problem Description

Given a dictionary containing product names and their quantities, use dictionary comprehension to filter products whose stock quantity is greater than zero.

### Sample Input

```python
products = {
    "Laptop": 10,
    "Mouse": 0,
    "Keyboard": 5,
    "Monitor": 0,
    "Headphones": 8
}
```

### Sample Output

```python
{
    "Laptop": 10,
    "Keyboard": 5,
    "Headphones": 8
}
```

### Logic

1. Iterate through the product dictionary using `items()`.
2. Extract each product name and quantity.
3. Check whether the quantity is greater than zero.
4. Store available products in a new dictionary using dictionary comprehension.

### Concepts Practiced

- Dictionary comprehension
- Dictionary `items()`
- Conditional filtering
- Dictionary iteration

### Learning Outcome

Learned to filter dictionary data using dictionary comprehension and conditional expressions.

---

## T03-P02: Department-wise Salary Revision

### Industry Scenario

An HR department approves a 10% salary increase for Engineering employees only.

### Problem Description

Given employee details containing department and salary information, use dictionary comprehension to create a new mapping of employee names to their revised salaries.

The revised salaries must be rounded to whole rupees.

### Sample Input

```python
employees = {
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000}
}
```

### Sample Output

```python
{
    "Asha": 88000,
    "Meena": 99000
}
```

### Logic

1. Iterate through employee records using `items()`.
2. Check whether the employee belongs to the Engineering department.
3. Increase the employee's salary by 10%.
4. Use `round()` to obtain a whole-number salary.
5. Store the employee name and revised salary in a new dictionary.

### Concepts Practiced

- Dictionary comprehension
- Conditional filtering
- Nested dictionary access
- `items()`
- `round()`

### Learning Outcome

Learned to perform bulk data updates using dictionary comprehension and conditional filtering.

---

## T03-P03: Suspicious IP Extraction from Server Logs

### Industry Scenario

A security analyst needs to identify unique IP addresses responsible for server errors and count how many errors each address generated.

### Problem Description

Given server log entries, extract IP addresses that generated HTTP status codes of 500 or above.

Use set comprehension to identify unique IP addresses and dictionary comprehension to calculate error counts.

### Sample Input

```python
logs = [
    "10.0.0.1 GET /home 200",
    "10.0.0.2 POST /pay 500",
    "10.0.0.3 GET /cart 502",
    "10.0.0.2 GET /pay 503"
]
```

### Sample Output

```python
ips = ['10.0.0.2', '10.0.0.3']

counts = {
    '10.0.0.2': 2,
    '10.0.0.3': 1
}
```

### Logic

1. Iterate through each log entry.
2. Split each log line using `split()`.
3. Extract the IP address and HTTP status code.
4. Filter entries with status codes greater than or equal to 500.
5. Use set comprehension to collect unique IP addresses.
6. Use dictionary comprehension to count errors for each IP.
7. Sort IP addresses for display.

### Concepts Practiced

- Set comprehension
- Dictionary comprehension
- String `split()`
- Conditional filtering
- `sum()`
- Sorting

### Learning Outcome

Learned basic server log analysis using set and dictionary comprehensions to identify suspicious IP addresses and count errors.

---

## T03-P04: Cinema Seat Availability Grid

### Industry Scenario

A cinema ticketing platform stores seat availability using a two-dimensional list.

A value of `1` represents a booked seat, while `0` represents a free seat.

### Problem Description

Use nested comprehensions to identify free seats and calculate occupancy percentages for each row.

Use `zip(*grid)` to calculate column-wise occupancy percentages.

### Sample Input

```python
grid = [
    [1, 0, 1],
    [0, 0, 1],
    [1, 1, 0]
]
```

### Sample Output

```python
free = ['A2', 'B1', 'B2', 'C3']

row_occupancy = [66.7, 33.3, 66.7]

column_occupancy = [66.7, 33.3, 66.7]
```

### Logic

1. Iterate through the 2D grid using nested comprehension.
2. Generate row labels using letters A, B, C, etc.
3. Generate seat numbers starting from 1.
4. Filter seats whose value is zero.
5. Calculate row occupancy using `sum()` and `len()`.
6. Use `zip(*grid)` to transpose rows into columns.
7. Calculate column occupancy percentages.
8. Round percentages to one decimal place.

### Concepts Practiced

- Nested list comprehension
- `enumerate()`
- `zip()`
- Unpacking operator
- Two-dimensional lists
- `sum()` and `len()`
- `round()`

### Learning Outcome

Learned to process two-dimensional data using nested comprehensions and calculate row-wise and column-wise occupancy percentages.

---

## T03-P05: Memory-Efficient Revenue Aggregation

### Industry Scenario

A finance application encounters an out-of-memory error while processing one million order records using list comprehension.

The solution is to use generator expressions for memory-efficient processing.

### Problem Description

Generate one million order amounts using the formula:

```python
amount = i % 2000
```

Calculate the total of amounts greater than 1000 using:

1. List comprehension
2. Generator expression

Use `tracemalloc` to measure and compare peak memory consumption.

### Sample Input

```python
n = 1_000_000
```

### Sample Output

```text
Total revenue: 749250000

List comprehension peak memory: approximately 8 MB or more

Generator expression peak memory: less than 0.1 MB
```

Memory measurements are indicative and depend on the system and Python version.

### Logic

1. Generate one million order amounts using modulo.
2. Filter amounts greater than 1000.
3. Use list comprehension to calculate the first total.
4. Use generator expression to calculate the second total.
5. Start memory tracking using `tracemalloc.start()`.
6. Measure peak memory using `get_traced_memory()`.
7. Stop tracking using `tracemalloc.stop()`.
8. Convert memory values from bytes to megabytes.
9. Calculate the difference between both approaches.

### Concepts Practiced

- List comprehension
- Generator expression
- Lazy evaluation
- `sum()`
- `tracemalloc`
- Memory profiling
- Memory optimization

### Learning Outcome

Learned how generator expressions reduce memory consumption by producing values one at a time instead of storing all intermediate values in memory.

---

## Overall Concepts Practiced

| Concept                  | Application                                        |
| ------------------------ | -------------------------------------------------- |
| List comprehension       | Creating filtered collections                      |
| Dictionary comprehension | Filtering and updating employee and inventory data |
| Set comprehension        | Extracting unique IP addresses                     |
| Nested comprehension     | Processing two-dimensional seat grids              |
| Conditional filtering    | Selecting records based on conditions              |
| `enumerate()`            | Accessing indexes and values                       |
| `zip(*grid)`             | Processing columns of a 2D list                    |
| Generator expression     | Memory-efficient data processing                   |
| Lazy evaluation          | Producing values only when required                |
| `tracemalloc`            | Measuring peak memory consumption                  |
| `sum()` and `round()`    | Aggregation and numerical calculations             |

## Industry Skills Learned

1. **Inventory Management:** Filtering available products using dictionary comprehension.
2. **Human Resource Management:** Applying department-specific salary revisions.
3. **Cybersecurity:** Extracting suspicious IP addresses and analyzing server errors.
4. **Ticketing Systems:** Processing seat availability and occupancy percentages.
5. **Financial Data Processing:** Using generator expressions to optimize memory consumption.

## Project Structure

```text
Topic-03-comprehensions/
│
├── README.md
│
├── t03-p01-in-stock-product-listing/
│   ├── src/
│   ├── pyproject.toml
│   └── requirements-dev.txt
│
├── t03-p02-department-wise-salary-revision/
│   ├── src/
│   ├── pyproject.toml
│   └── requirements-dev.txt
│
├── t03-p03-suspicious-ip-extraction/
│   ├── src/
│   ├── pyproject.toml
│   └── requirements-dev.txt
│
├── t03-p04-cinema-seat-availability-grid/
│   ├── src/
│   ├── pyproject.toml
│   └── requirements-dev.txt
│
└── t03-p05-memory-efficient-revenue-aggregation/
    ├── src/
    ├── pyproject.toml
    └── requirements-dev.txt
```

## Conclusion

Topic 3 provided practical experience with Python comprehensions and efficient data processing techniques.

Through five industry-oriented problems, the exercises covered list, dictionary, set, and nested comprehensions, along with generator expressions and memory profiling.

These concepts help write concise, readable, and memory-efficient Python programs for real-world applications.
