"""
TOPIC: Control flow
WHAT:  Choosing which code runs
USE:   Decisions

Conditions are checked top to bottom; only the first true branch runs.
Indentation marks the block.
"""

# === 1. IF / ELIF / ELSE ===
# Run different code depending on a value, e.g. pass or fail.
score = 75
if score >= 90:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"
print(grade)                              # B

# === 2. ONE LINE IF ===
# Good for picking between two values; use a normal if for anything longer.
print("pass" if score >= 50 else "fail")  # pass

# === 3. OPERATORS ===
# Combine conditions. "and" / "or" stop as soon as the answer is known.
print(0 < score < 100)                    # True
print(score > 50 and not score > 90)      # True
print(score < 10 or score == 75)          # True
print("a" in "cat", None is None)         # True True

# === 4. MATCH (3.10+) ===
# Cleaner than many elifs when comparing one value to fixed options, e.g.
# status codes.
status = 404
match status:
    case 200 | 201:
        print("ok")
    case 404:
        print("not found")                # not found
    case _:
        print("other")

# === 5. GOTCHAS ===
# So "if items:" means "if the list is not empty".
# Falsy: False, None, 0, "", [], {}, set(), ()
print(bool([]), bool([0]))                # False True
