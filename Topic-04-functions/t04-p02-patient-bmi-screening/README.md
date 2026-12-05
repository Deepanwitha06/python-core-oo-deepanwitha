# T04-P02: Patient BMI Screening

## Problem Description

A clinic application calculates a patient's BMI during
check-in and assigns a corresponding BMI category.

The function validates inputs and returns BMI and
category together as a tuple.

## Sample Input

```python
bmi_and_category(70, 1.75)
bmi_and_category(95, 1.70)
```

## Sample Output

```text
(22.86, 'Normal')
(32.87, 'Obese')
```

## Logic

1. Define the bmi_and_category() function.
2. Accept weight and height as parameters.
3. Validate that both values are positive.
4. Raise ValueError for invalid inputs.
5. Calculate BMI using weight / height squared.
6. Determine the BMI category using conditional statements.
7. Round BMI to two decimal places.
8. Return BMI and category as a tuple.

## Concepts Practiced

- Functions
- Return values
- Multiple return values
- Tuples
- Tuple unpacking
- Type hints
- Input validation
- ValueError
- Conditional statements
- round()

## Learning Outcome

Learned how to return multiple values cleanly using
tuples and validate function inputs at the function
boundary using ValueError.
