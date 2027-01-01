"""
TOPIC: Comprehensions
WHAT:  Build a collection in one line
USE:   Simple transform and/or filter

A short form of "loop, check, collect". Use it to reshape data, e.g. get all
IDs from results.
"""

# === 1. LIST ===
# Read it as: what to keep, for each item, (only if).
print([x * 2 for x in range(4)])              # [0, 2, 4, 6]

# filter
print([x for x in range(6) if x % 2 == 0])    # [0, 2, 4]

# if / else goes before "for"
print(["even" if x % 2 == 0 else "odd" for x in range(2)])  # ['even', 'odd']

# === 2. DICT AND SET ===
# Build lookups (name -> value) or unique values from existing data.
print({x: x * x for x in range(3)})           # {0: 0, 1: 1, 2: 4}

print(sorted({c for c in "banana"}))          # ['a', 'b', 'n']

# === 3. NESTED (flatten) ===
# The for parts are written in the same order as nested loops.
print([n for row in [[1, 2], [3]] for n in row])  # [1, 2, 3]

# === 4. GENERATOR (no list kept in memory) ===
# Produces items one at a time, good for large data. Can only be used once.
print(sum(x * x for x in range(4)))           # 14

# === 5. GOTCHAS ===
# If it is hard to read, use a normal loop
