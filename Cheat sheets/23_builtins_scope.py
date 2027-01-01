"""
TOPIC: Built-in functions and scope
WHAT:  Functions always available, and where a name can be seen
USE:   Shorter code for common jobs

Built-ins need no import. Scope decides which variable a name refers to.
"""

# === 1. TRANSFORM AND FILTER ===
# Apply a rule to many items without writing a loop.
# map(func, items): apply func to each item
print(list(map(int, ["1", "2"])))             # [1, 2]

# filter(func, items): keep items where func is true
print(list(filter(str.isdigit, ["1", "a"])))  # ['1']

# === 2. CHECK MANY ===
# Handy for assertions over lists.
# all(): every item is true
print(all(code == 200 for code in [200, 200]))  # True

# any(): at least one item is true
print(any(code >= 500 for code in [200, 503]))  # True

# === 3. ORDER AND SUMMARIZE ===
times = [30, 10, 20]
# sorted(): new sorted list; key= sets what to sort by
print(sorted(times, reverse=True))     # [30, 20, 10]

# reversed(): items from last to first
print(list(reversed(times)))           # [20, 10, 30]

# min(), max(), sum(), len()
print(min(times), max(times), sum(times), len(times))  # 10 30 60 3

# abs() and round()
print(abs(-3), round(3.456, 2))        # 3 3.46

# === 4. INSPECT ===
# Find out what an object is and what it can do.
# isinstance(): check the type
print(isinstance(5, (int, float)))     # True

# getattr(): read an attribute by its name, with a fallback
print(getattr("x", "size", 0))         # 0

# dir() lists attributes, help() shows documentation
print("upper" in dir(str))             # True

# === 5. SCOPE ===
# Python searches: Local, Enclosing, Global, Built-in.
count = 0

def local_change():
    count = 5           # new local variable
    return count

print(local_change(), count)           # 5 0

# global: change the module variable (use rarely)
def global_change():
    global count
    count += 1

global_change()
print(count)                           # 1

# nonlocal: change a variable of the outer function
def counter():
    n = 0
    def step():
        nonlocal n
        n += 1
        return n
    return step

tick = counter()
print(tick(), tick())                  # 1 2

# === 6. GOTCHAS ===
# Naming a variable "list" or "sum" hides the built-in.
# map() and filter() can only be read once.
