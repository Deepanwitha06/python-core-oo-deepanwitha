# T03-P02: Department-wise Salary Revision

## Problem Description

HR approves a 10% salary increase for Engineering department employees only.

The program uses dictionary comprehension to create a new mapping containing employee names and their revised salaries.

## Sample Input

```python
{
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000}
}
```

## Sample Output

```python
{'Asha': 88000, 'Meena': 99000}
```

## Logic

1. Iterate through employee records using items().
2. Check whether the department is Engineering.
3. Increase the salary by 10%.
4. Round the revised salary to a whole number.
5. Store the employee name and revised salary in a new dictionary.

## Concepts Practiced

- Dictionary comprehension
- Conditional filtering
- Dictionary items()
- Dictionary access
- round() function

## Learning Outcome

Learned to use dictionary comprehension for bulk salary updates based on department conditions.
