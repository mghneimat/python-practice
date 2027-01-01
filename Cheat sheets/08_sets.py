"""
TOPIC: Sets
WHAT:  Unordered collection of unique items
USE:   Removing duplicates, fast lookup, comparing groups

Finds items very fast (by hash) and drops duplicates. No positions, so no
s[0].
Example: compare expected vs actual IDs in a test.
"""

# === 1. CREATE ===
# Turning a list into a set is the quickest way to remove duplicates.
# sorted() is used below so the output order is stable
s = {1, 2, 2, 3}
print(sorted(s))                          # [1, 2, 3]

# === 2. CHANGE ===
# Track what you have already seen, e.g. visited URLs.
# add(x)
s.add(4)
print(sorted(s))                          # [1, 2, 3, 4]
# update(items): add several
s.update([5, 6])
print(sorted(s))                          # [1, 2, 3, 4, 5, 6]
# remove(x): error if missing
s.remove(6)
# discard(x): no error if missing
s.discard(99)
print(sorted(s))                          # [1, 2, 3, 4, 5]
# pop(): remove and return any item
item = s.pop()
print(len(s))                             # 4
# copy(): shallow copy
other = s.copy()
# clear(): remove everything
other.clear()
print(other)                              # set()

# === 3. COMBINE (return a new set) ===
# Compare two groups without writing loops. Originals stay unchanged.
a, b = {1, 2, 3}, {3, 4}
# union(): in either, same as a | b
# Use to merge two groups without duplicates.
print(sorted(a.union(b)))                 # [1, 2, 3, 4]
# intersection(): in both, same as a & b
# Use to find what both runs share, e.g. tests failing twice.
print(sorted(a.intersection(b)))          # [3]
# difference(): in a only, same as a - b
# Use to find what is missing: expected - actual.
print(sorted(a.difference(b)))            # [1, 2]
# symmetric_difference(): in one only, same as a ^ b
# Use to find every mismatch between two groups.
print(sorted(a.symmetric_difference(b)))  # [1, 2, 4]

# === 4. COMBINE IN PLACE ===
# Same ideas, but the left set is changed instead of creating a new one.
# intersection_update(): keep shared items
c = a.copy(); c.intersection_update(b)
print(sorted(c))                          # [3]
# difference_update(): drop items found in b
c = a.copy(); c.difference_update(b)
print(sorted(c))                          # [1, 2]
# symmetric_difference_update(): keep items in one only
c = a.copy(); c.symmetric_difference_update(b)
print(sorted(c))                          # [1, 2, 4]

# === 5. COMPARE ===
# Yes/no questions, e.g. are all required fields present?
# issubset(): all of mine are in the other
print({1}.issubset(a))                    # True
# issuperset(): I contain all of the other
print(a.issuperset({1, 2}))               # True
# isdisjoint(): nothing shared
print(a.isdisjoint(b))                    # False

# === 6. GOTCHAS ===
# {} is an empty dict; use set() for an empty set
print(type({}).__name__)                  # dict
