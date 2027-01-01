"""
TOPIC: Functions
WHAT:  Named, reusable blocks of code
USE:   Avoiding repetition

Parameters are the inputs, return sends the result back (None if there is no
return).
"""

# === 1. DEFINE AND RETURN ===
# Write logic once and call it many times. Defaults make arguments optional.
def add(a, b=10):
    """Return a + b."""
    return a + b
print(add(1), add(1, 2))        # 11 3

# keyword arguments
print(add(b=5, a=1))            # 6

# === 2. *ARGS AND **KWARGS ===
# Accept any number of arguments, common in wrappers and helpers.
def show(*args, **kwargs):
    return args, kwargs
print(show(1, 2, x=3))          # ((1, 2), {'x': 3})

# unpack when calling
print(add(*[2, 3]))             # 5

# === 3. KEYWORD-ONLY (after *) ===
# Forces the caller to name the argument, so calls stay readable.
def connect(host, *, timeout=5):
    return f"{host}:{timeout}"
print(connect("db", timeout=9)) # db:9

# === 4. LAMBDA ===
# A tiny unnamed function, mostly used as a sort or filter key.
print(sorted(["bbb", "a"], key=lambda s: len(s)))  # ['a', 'bbb']

# === 5. TYPE HINTS (not enforced) ===
# Document what is expected; editors and tools like mypy use them to find
# mistakes.
def double(n: int) -> int:
    return n * 2
print(double("ab"))             # abab

# === 6. DECORATOR ===
# Wraps a function to add behavior (retry, timing, logging) without editing
# it.
def loud(func):
    def wrapper(*args):
        return func(*args).upper()
    return wrapper

@loud
def greet(name):
    return f"hi {name}"
print(greet("sam"))             # HI SAM

# === 7. GOTCHAS ===
# Use items=None, then create the list inside the function.
# A default list is created once and shared
def bad(x, items=[]):
    items.append(x)
    return items
bad(1)
print(bad(2))                   # [1, 2]
