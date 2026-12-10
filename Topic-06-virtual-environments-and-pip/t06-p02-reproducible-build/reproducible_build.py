
import os
import sys
import subprocess
import venv
from pathlib import Path

# Step 1: Get the current Python interpreter
current_python = Path(sys.executable)

# Step 2: Freeze installed packages into requirements.txt
print("Step 1: Freezing installed packages...")

with open("requirements.txt", "w") as file:
    subprocess.run(
        [str(current_python), "-m", "pip", "freeze"],
        stdout=file,
        check=True
    )

print("requirements.txt created successfully!")

# Step 3: Create a brand-new virtual environment
print("\nStep 2: Creating a new virtual environment...")

venv_path = Path(".venv2")
venv.create(venv_path, with_pip=True)

# Get new environment's Python interpreter
if os.name == "nt":
    new_python = venv_path / "Scripts" / "python.exe"
else:
    new_python = venv_path / "bin" / "python"

# Step 4: Install packages from requirements.txt
print("\nStep 3: Installing packages...")

subprocess.run(
    [str(new_python), "-m", "pip", "install", "-r", "requirements.txt"],
    check=True
)

# Step 5: Freeze packages from the new environment
print("\nStep 4: Comparing package versions...")

new_packages = subprocess.run(
    [str(new_python), "-m", "pip", "freeze"],
    capture_output=True,
    text=True,
    check=True
).stdout.splitlines()

# Get original package versions
original_packages = subprocess.run(
    [str(current_python), "-m", "pip", "freeze"],
    capture_output=True,
    text=True,
    check=True
).stdout.splitlines()

# Step 6: Compare both environments
if sorted(original_packages) == sorted(new_packages):
    print("\nSUCCESS: Both environments are identical!")
    print("All package versions match.")
else:
    print("\nERROR: Package versions do not match!")

    print("\nPackages in original environment:")
    print("\n".join(sorted(original_packages)))

    print("\nPackages in new environment:")
    print("\n".join(sorted(new_packages)))

# Display exit result
print("\nBuild verification completed.")