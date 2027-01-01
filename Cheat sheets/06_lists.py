"""
TOPIC: Lists
WHAT:  Ordered, changeable collection
USE:   When order matters and items change

Use for test cases, results, rows: order is kept and duplicates are allowed.
Fixed data: tuple. Unique items or fast lookup: set. Lookup by name: dict.
"""

# === 1. CREATE AND SLICE ===
# Positions start at 0; negative positions count from the end.
nums = [3, 1, 2]
print(nums[0], nums[-1])   # 3 2
print(nums[:2])            # [3, 1]

# === 2. ALL METHODS ===
# Most of these change the list itself and return None.
# append(x): add to the end
# Typical use: collect results inside a loop.
nums.append(4)
print(nums)                # [3, 1, 2, 4]
# extend(items): add several
# append would add the whole list as one item; extend adds each item.
nums.extend([5, 1])
print(nums)                # [3, 1, 2, 4, 5, 1]
# insert(i, x): add at position
nums.insert(0, 9)
print(nums)                # [9, 3, 1, 2, 4, 5, 1]
# remove(x): delete first match, error if missing
nums.remove(9)
print(nums)                # [3, 1, 2, 4, 5, 1]
# pop(i): remove and return, last by default
# Use to process items like a stack (last) or queue (pop(0), slow on big
# lists).
print(nums.pop())          # 1
# index(x): first position, error if missing
print(nums.index(2))       # 2
# count(x): number of matches
print(nums.count(3))       # 1
# sort(): sort in place, returns None
# Use sorted() if you need to keep the original order too.
nums.sort()
print(nums)                # [1, 2, 3, 4, 5]
# reverse(): reverse in place
nums.reverse()
print(nums)                # [5, 4, 3, 2, 1]
# copy(): shallow copy
# Use before changing a list someone else still needs.
other = nums.copy()
# clear(): remove everything
other.clear()
print(other)               # []

# === 3. COMMON PATTERNS ===
# Built-in functions answer common questions: how many, total, biggest.
print(sorted(nums, reverse=False))         # [1, 2, 3, 4, 5]
print(len(nums), sum(nums), max(nums))     # 5 15 5

# === 4. GOTCHAS ===
# = never copies; it gives the same list a second name.
a = [1]
b = a                      # same list, not a copy
b.append(2)
print(a)                   # [1, 2]
