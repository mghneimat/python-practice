"""
TOPIC: Variables and types
WHAT:  Names that point to values
USE:   Storing and converting data

A variable is a label pointing to an object; the type belongs to the object,
not the name.
Use int for counts, float for measurements, str for text, bool for yes/no,
None for "no value".
"""

# === 1. CREATE ===
# Store a value once and reuse it by name.
age, price, name, active, nothing = 25, 9.5, "Sam", True, None
print(type(age).__name__, type(price).__name__)  # int float

# === 2. CONVERT ===
# Input, files and environment variables give text, so convert before math or
# comparing.
print(int("42") + 1)          # 43

print(float("2.5"))           # 2.5

print(str(10) + "a")          # 10a

print(bool(""), bool("x"))    # False True

# === 3. INT METHODS ===
# Mostly low level: binary protocols, flags and file formats. Rare in daily
# code.
# bit_length(): bits needed to store the number
print((10).bit_length())            # 4

# bit_count(): number of 1 bits (3.10+)
print((10).bit_count())             # 2

# to_bytes(length, order): int to bytes
# Use when a protocol or binary file needs numbers as raw bytes.
print((258).to_bytes(2, "big"))     # b'\x01\x02'

# from_bytes(bytes, order): bytes to int
print(int.from_bytes(b"\x01\x02", "big"))  # 258

# as_integer_ratio(): as a fraction
print((5).as_integer_ratio())       # (5, 1)

# conjugate(): complex conjugate, same value for int
print((5).conjugate())              # 5

# is_integer(): always True for int (3.12+)
if hasattr(int, "is_integer"):
    print((5).is_integer())         # True

# === 4. FLOAT METHODS ===
# Rarely needed; useful to check or inspect how a number is really stored.
# is_integer(): no decimal part
# Use before converting to int, so you don't silently lose the decimals.
print((2.0).is_integer())           # True

# as_integer_ratio(): as a fraction
print((0.5).as_integer_ratio())     # (1, 2)

# hex(): hexadecimal text
print((1.5).hex())                  # 0x1.8000000000000p+0

# fromhex(text): hexadecimal text to float
print(float.fromhex("0x1.8p0"))     # 1.5

# conjugate(): same value for float
print((1.5).conjugate())            # 1.5

# from_number(x): number to float (3.14+)
if hasattr(float, "from_number"):
    print(float.from_number(3))     # 3.0

# === 5. GOTCHAS ===
# Floats are stored in binary, so some decimals are approximate. Use
# decimal.Decimal for money.
print(0.1 + 0.2 == 0.3)       # False

print(round(0.1 + 0.2, 2))    # 0.3
