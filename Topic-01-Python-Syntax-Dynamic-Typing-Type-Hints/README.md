# T01-P01: Electricity Bill by Tariff Slabs

## Problem

Calculate a household electricity bill using progressive
tariff slabs.

## Tariff Structure

| Units                | Rate              |
| -------------------- | ----------------- |
| First 100 units      | Free              |
| Next 100 units       | Rs. 2.50 per unit |
| Above 200 units      | Rs. 4.00 per unit |
| Fixed monthly charge | Rs. 50            |

## Concepts Covered

- User input
- Type conversion
- if/elif/else
- Arithmetic operators
- Input validation
- ValueError
- try/except
- f-strings
- Formatted output

## Sample Input

```text
Units consumed: 250
```

## Expected Output

```text
Units: 250
Energy charge: 450.00
Fixed charge: 50.00
Total payable: 500.00
```

## Program Logic

1. Read the units consumed.
2. Reject negative units.
3. If units are up to 100, energy charge is zero.
4. If units are between 101 and 200, charge
   Rs. 2.50 for units above 100.
5. If units exceed 200, charge Rs. 2.50 for the
   next 100 units and Rs. 4.00 for remaining units.
6. Add the fixed monthly charge of Rs. 50.
7. Print the bill using formatted output.

## Outcome

Implemented a progressive slab-based billing system
using conditional statements and f-strings.
