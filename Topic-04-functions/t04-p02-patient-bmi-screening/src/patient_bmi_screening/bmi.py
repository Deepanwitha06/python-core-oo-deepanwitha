"""Program: Patient BMI Screening

Description:
Calculates a patient's Body Mass Index and
classifies the patient into a BMI category.

Concepts: Functions, return values, tuples,
          type hints, input validation,
          ValueError, and conditional statements.
"""


def bmi_and_category(weight_kg, height_m) -> tuple[float, str]:

    # Validate weight and height.
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive")

    # Calculate BMI.
    bmi = weight_kg / (height_m ** 2)

    # Determine BMI category.
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    # Return BMI and category as a tuple.
    return round(bmi, 2), category


# Calculate BMI for patients.
print(bmi_and_category(70, 1.75))
print(bmi_and_category(95, 1.70))