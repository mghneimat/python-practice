"""
TOPIC: Tuples
WHAT:  Ordered, unchangeable collection
USE:   Fixed records, dict keys, returning several values

Like a list that can't change, which protects data that should stay as it
is.
Example: a locator pair ("id", "login") or a row returned from a database.
"""

# === 1. CREATE AND UNPACK ===
# Unpacking gives each position a readable name; *rest collects the leftovers.
point = (2, 5)
x, y = point
print(x, y)                  # 2 5
first, *rest = (1, 2, 3)
print(first, rest)           # 1 [2, 3]

# === 2. ALL METHODS ===
# Only two, because a tuple can't be changed.
t = (1, 2, 2)
# count(x): number of matches
print(t.count(2))            # 2
# index(x): first position, error if missing
print(t.index(2))            # 1

# === 3. COMMON PATTERNS ===
# Swapping and returning several values from a function both use tuples.
a, b = 1, 2
a, b = b, a                  # swap
print(a, b)                  # 2 1

# === 4. GOTCHAS ===
# The comma makes the tuple, not the brackets.
# One item needs a comma
print(type((1)).__name__, type((1,)).__name__)  # int tuple
