"""
TOPIC: Environment variables and config
WHAT:  Settings kept outside the code
USE:   Different URLs and secrets for dev, test and CI

Never write passwords or tokens in code: they stay in git history.
"""
import json, os, tempfile
from pathlib import Path

# === 1. READ ===
# Values are always text.
os.environ["APP_URL"] = "https://test.local"   # set here for the demo
print(os.environ["APP_URL"])            # https://test.local

# get() / getenv(): default when the variable is missing
print(os.getenv("NO_SUCH_VAR", "dev"))  # dev

# === 2. CONVERT ===
os.environ["TIMEOUT"] = "30"
print(int(os.environ["TIMEOUT"]) + 1)   # 31

# Booleans: compare the text, bool("false") is True
os.environ["HEADLESS"] = "false"
print(os.environ["HEADLESS"].lower() == "true")  # False

# === 3. REQUIRED VALUES ===
# Fail early with a clear message.
def require(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing variable: {name}")
    return value

print(require("APP_URL"))               # https://test.local

# === 4. SET IN THE TERMINAL ===
# macOS/Linux:  export APP_URL=https://test.local
# PowerShell:   $env:APP_URL="https://test.local"

# === 5. .env FILE (local development) ===
# pip install python-dotenv
# from dotenv import load_dotenv
# load_dotenv()      reads .env into os.environ
# Add .env to .gitignore.

# === 6. CONFIG FILE (non-secret settings) ===
path = Path(tempfile.mkdtemp()) / "config.json"
path.write_text(json.dumps({"retries": 2}), encoding="utf-8")
print(json.loads(path.read_text(encoding="utf-8"))["retries"])  # 2

# === 7. GOTCHAS ===
# Don't print secrets; CI logs are often shared.
