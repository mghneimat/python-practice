"""
TOPIC: Modules and virtual environments
WHAT:  Module = a .py file, venv = isolated packages per project
USE:   Organizing code and dependencies

Split code into files and reuse it. A venv stops one project's packages
breaking another's.
"""

# === 1. IMPORT ===
# Use ready-made code from Python's standard library or installed packages.
import math
from pathlib import Path
import datetime as dt
print(math.sqrt(16))        # 4.0
print(Path("a/b.py").stem)  # b
print(dt.date(2026, 1, 1))  # 2026-01-01

# === 2. YOUR OWN MODULE ===
# Put shared helpers in one file and import them where needed.
# helpers.py defines greet(); then: from helpers import greet

# === 3. MAIN GUARD ===
# Lets a file work both as a script and as an importable module.
# Runs only when the file is executed, not when imported
if __name__ in ("__main__", "<run_path>"):
    print("run directly")   # run directly

# === 4. TERMINAL COMMANDS ===
# requirements.txt lets teammates and CI install the same packages.
# python -m venv .venv
# source .venv/bin/activate        (Windows: .venv\Scripts\activate)
# pip install requests
# pip freeze > requirements.txt
# pip install -r requirements.txt
# deactivate

# === 5. GOTCHAS ===
# Python would import your file instead of the real module.
# Don't name your file like a module (re.py, json.py)
