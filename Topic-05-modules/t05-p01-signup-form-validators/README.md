# T05-P01: Signup Form Validators Module

## Objective
Create a reusable Python module for validating signup
email addresses and passwords.

## Industry Scenario
Multiple web applications need consistent email and
password validation. A shared module avoids duplicate
validation logic.

## Concepts Covered
- Python modules
- Custom imports
- Python packages
- Regular expressions
- Type hints
- Boolean validation
- Pytest

## Project Structure
- validators.py: Email and password validation.
- signup.py: Combines validation results.
- __init__.py: Package initialization.
- test_signup.py: Unit tests.

## Validation Rules

### Email
Must follow a valid email format.

### Password
- Minimum 8 characters.
- At least one uppercase letter.
- At least one digit.
- At least one symbol.

## Sample Input

```python
signup("asha@x.com", "Passw0rd!")
signup("asha", "abc")
```

## Sample Output

```text
{'ok': True, 'errors': []}
{'ok': False, 'errors': ['invalid_email', 'weak_password']}
```
`
