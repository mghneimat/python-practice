"""
TOPIC: JSON and CSV
WHAT:  Common data file formats
USE:   API data, test data

JSON: nested data, used by APIs and config. CSV: flat rows, used by
spreadsheets and test data.
"""
import csv, json, os, tempfile
os.chdir(tempfile.mkdtemp())

# === 1. JSON TEXT ===
# Convert between Python objects and JSON strings, e.g. request and response
# bodies.
# dumps(): object to string
text = json.dumps({"ok": True, "n": None})
print(text)                      # {"ok": true, "n": null}

# loads(): string to object
print(json.loads(text)["ok"])    # True

# === 2. JSON FILE ===
# Save settings or expected results and load them in tests.
# dump(): object to file
with open("d.json", "w") as f:
    json.dump({"a": 1}, f, indent=2)

# load(): file to object
with open("d.json") as f:
    print(json.load(f))          # {'a': 1}

# === 3. CSV WITH LISTS ===
# Simple rows; newline="" prevents blank lines on Windows.
# writer(): writerow, writerows
with open("d.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["name", "age"])
    w.writerows([["Sam", 30]])

# reader(): rows as lists
with open("d.csv", newline="") as f:
    print(list(csv.reader(f)))   # [['name', 'age'], ['Sam', '30']]

# === 4. CSV WITH DICTS ===
# Access columns by header name, so column order doesn't matter.
# DictReader: rows as dicts
with open("d.csv", newline="") as f:
    print(list(csv.DictReader(f)))  # [{'name': 'Sam', 'age': '30'}]

# DictWriter: writeheader, writerow
with open("e.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["id"])
    w.writeheader()
    w.writerow({"id": 1})

# === 5. GOTCHAS ===
# CSV values are always strings
# JSON keys become strings
print(json.loads(json.dumps({1: 2})))  # {'1': 2}
