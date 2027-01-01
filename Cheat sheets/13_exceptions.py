"""
TOPIC: Exceptions
WHAT:  Errors you can catch
USE:   Handling failures without crashing

When something fails, Python raises an exception; if nothing catches it, the
program stops.
Catch only what you can handle. In tests, hiding errors can turn a failure
into a false pass.
"""

# === 1. TRY / EXCEPT / ELSE / FINALLY ===
# else runs if nothing failed; finally always runs, used for cleanup.
try:
    result = 10 / 2
except ZeroDivisionError:
    print("cannot divide")
else:
    print(result)           # 5.0
finally:
    print("done")           # done

# === 2. SEVERAL TYPES AND THE MESSAGE ===
# "as e" gives you the error object for messages and logs.
try:
    int("x")
except (ValueError, TypeError) as e:
    print(type(e).__name__) # ValueError

# === 3. RAISE AND CUSTOM ERRORS ===
# Your own error types say what went wrong in your app's terms.
class AgeError(Exception):
    pass
try:
    raise AgeError("too young")
except AgeError as e:
    print(e)                # too young

# === 4. CHAIN ===
# "from e" keeps the original cause in the traceback, which helps debugging.
try:
    try:
        {}["k"]
    except KeyError as e:
        raise AgeError("bad data") from e
except AgeError as e:
    print(repr(e.__cause__))  # KeyError('k')

# === 5. ASSERT (for tests, not for input checks) ===
# Stops if something that must be true isn't. Can be switched off with python
# -O.
assert 1 + 1 == 2, "math is broken"

# === 6. COMMON TYPES ===
# Recognizing the name usually tells you where to look.
# ValueError, TypeError, KeyError, IndexError,
# AttributeError, FileNotFoundError, ZeroDivisionError

# === 7. GOTCHAS ===
# Avoid bare "except:", it also catches Ctrl+C
