
# T05-P02: Logistics Unit Conversion Module

## Objective
Create a reusable module for converting distance and weight units.

## Industry Scenario
A shipping company needs consistent unit conversions across
multiple applications and a command-line interface.

## Concepts Covered
- Python modules
- Module-level constants
- Custom imports
- Functions
- sys.argv
- if __name__ == "__main__"
- Command-line execution

## Conversion Functions

- km_to_miles(kilometers): Converts kilometers to miles.
- kg_to_lb(kilograms): Converts kilograms to pounds.

## Constants

- KM_TO_MILES = 0.621371
- KG_TO_LB = 2.20462

## Run

```powershell
python -m logistics.units 5 km
python -m logistics.units 10 kg
```

## Expected Output

```text
3.11 miles
22.05 lb
```
