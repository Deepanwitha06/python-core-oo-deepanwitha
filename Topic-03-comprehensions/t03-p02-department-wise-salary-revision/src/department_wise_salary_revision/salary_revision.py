"""
Program: Department-wise Salary Revision

Description:
Revises salaries by 10 percent for Engineering
employees and displays the updated salary mapping.

Concepts: Dictionary comprehension, conditional filtering,
          dictionary access, and round().
"""

employees = {
    "Asha": {"dept": "Eng", "salary": 80000},
    "Ravi": {"dept": "HR", "salary": 50000},
    "Meena": {"dept": "Eng", "salary": 90000}
}


def revise_salary(employees):
    # Revise salaries only for Engineering employees.
    revised_salaries = {
        name: round(details["salary"] * 1.10)
        for name, details in employees.items()
        if details["dept"] == "Eng"
    }

    return revised_salaries


result = revise_salary(employees)

print("Revised Engineering Salaries:")
print(result)
