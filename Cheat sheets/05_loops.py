"""
TOPIC: Loops
WHAT:  Repeating code
USE:   for = over items, while = until a condition changes

for: you have items or a known count. while: you wait for something, e.g.
retry until ready.
"""

# === 1. FOR AND RANGE ===
# range(start, stop, step) produces numbers one by one; stop is not included.
for i in range(1, 6, 2):
    print(i, end=" ")        # prints 1 3 5
print()
print(list(range(3)))        # [0, 1, 2]

# === 2. WHILE ===
# Make sure the condition eventually becomes false, or the loop never ends.
n = 3
while n > 0:
    n -= 1
print(n)                     # 0

# === 3. ENUMERATE AND ZIP ===
# enumerate gives position + item; zip walks two lists side by side (stops at
# the shorter).
print(list(enumerate("ab", start=1)))   # [(1, 'a'), (2, 'b')]
print(list(zip([1, 2], ["x", "y"])))    # [(1, 'x'), (2, 'y')]

# === 4. BREAK, CONTINUE, ELSE ===
# break: stop early once found. continue: skip items you don't care about.
for x in [1, 2, 3, 4]:
    if x == 2:
        continue             # skip this one
    if x == 4:
        break                # stop the loop
    print(x, end=" ")        # prints 1 3
print()
# else runs only if the loop did not break
for x in [1, 3]:
    if x == 2:
        break
else:
    print("not found")       # not found

# === 5. GOTCHAS ===
# It skips items. Build a new list instead.
# Don't remove items from a list while looping over it
