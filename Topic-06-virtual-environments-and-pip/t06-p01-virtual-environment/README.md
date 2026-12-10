# Exercise 6.1 – New Developer Onboarding Environment

## Objective

Create an isolated Python virtual environment, install the requests package, and verify that the project uses its own Python interpreter.

## Steps Performed

1. Created a virtual environment using `py -m venv .venv`.
2. Activated the environment using PowerShell.
3. Installed the requests package using pip.
4. Verified the interpreter path using `sys.executable`.
5. Checked installed packages using `pip list`.
6. Deactivated the virtual environment.

## Commands

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install requests
python -c "import sys; print(sys.executable)"
py -m pip list
deactivate
```

## Expected Result

The Python interpreter path points to the project's `.venv` directory, and requests is installed inside the isolated environment.

## Industry Skill Learned

- Python virtual environments.
- Project dependency isolation.
- pip package installation.
- Interpreter verification.
- Professional Python project setup.

**Conclusion:** Every Python project should use its own virtual environment to avoid dependency conflicts.
