"""
TOPIC: Strings
WHAT:  Unchangeable text
USE:   Any text; methods return a new value

A string never changes: every method returns a new one, so save the result
(s = s.strip()).
Used for messages, URLs, file content and UI text you compare in tests.
"""

# === 1. CREATE, SLICE, FORMAT ===
# Slicing [start:stop:step] takes part of a string; stop is not included.
s = "hello World"
print(s[0], s[-1])        # h d

print(s[0:5])             # hello

print(s[::-1])            # dlroW olleh

print(f"{s} x{2 + 1}")    # hello World x3

# === 2. CASE ===
# Mostly used to compare text while ignoring upper/lower case, or to tidy text
# for display.
# capitalize(): first letter upper, rest lower
print(s.capitalize())     # Hello world

# casefold(): aggressive lower, for comparing
# Better than lower() for comparing text in other languages.
print("Straße".casefold())  # strasse

# lower(): all lower case
print(s.lower())          # hello world

# upper(): all upper case
print(s.upper())          # HELLO WORLD

# swapcase(): flip case
print(s.swapcase())       # HELLO wORLD

# title(): capitalize each word
print(s.title())          # Hello World

# === 3. SEARCH ===
# Check whether text contains something and where, e.g. an error code in a log
# line.
# count(sub): number of matches
print(s.count("l"))       # 3

# find(sub): first position, -1 if missing
# Use find when "missing" is normal; use index when missing is a bug.
print(s.find("o"))        # 4

# rfind(sub): last position, -1 if missing
print(s.rfind("o"))       # 7

# index(sub): like find, error if missing
print(s.index("o"))       # 4

# rindex(sub): like rfind, error if missing
print(s.rindex("o"))      # 7

# startswith(prefix)
print(s.startswith("he")) # True

# endswith(suffix)
print(s.endswith("ld"))   # True

# === 4. CHECKS (return True/False) ===
# Validate text before using it, e.g. a form field or user input.
# isalnum(): only letters and numbers
print("a1".isalnum())     # True

# isalpha(): only letters
print("ab".isalpha())     # True

# isascii(): only ASCII characters
print("é".isascii())      # False

# isdecimal(): only decimal digits, safest before int()
print("12".isdecimal())   # True

# isdigit(): digits, includes superscripts
print("²".isdigit())      # True

# isnumeric(): any numeric character, includes fractions
print("½".isnumeric())    # True

# isidentifier(): valid variable name
print("my_var".isidentifier())  # True

# islower(): all letters lower
print("abc".islower())    # True

# isupper(): all letters upper
print("ABC".isupper())    # True

# istitle(): every word capitalized
print("Hi There".istitle())  # True

# isspace(): only whitespace
print("  ".isspace())     # True

# isprintable(): no control characters
print("a\n".isprintable())  # False

# === 5. CLEAN AND REPLACE ===
# Real data often has extra spaces, prefixes or symbols; clean it before
# comparing.
# strip(): trim both ends
print("  hi  ".strip())   # hi

# lstrip(chars): trim left
print("xxhi".lstrip("x")) # hi

# rstrip(chars): trim right
print("hixx".rstrip("x")) # hi

# removeprefix(p): remove exact start (3.9+)
print("test_login".removeprefix("test_"))  # login

# removesuffix(x): remove exact end (3.9+)
print("app.py".removesuffix(".py"))        # app

# replace(old, new)
print("a-b-c".replace("-", "+"))           # a+b+c

# maketrans(): build a character map
# Use for many single-character replacements in one pass.
table = str.maketrans("abc", "123")
# translate(table): apply the map
print("aabc".translate(table))             # 1123

# === 6. SPLIT AND JOIN ===
# Turn a line into parts (CSV, key=value) and build it back.
# split(sep): string to list
print("a,b,c".split(","))        # ['a', 'b', 'c']

# rsplit(sep, n): split from the right
print("a,b,c".rsplit(",", 1))    # ['a,b', 'c']

# splitlines(): split on line breaks
print("a\nb".splitlines())       # ['a', 'b']

# partition(sep): 3 parts at first match
# Safer than split for key=value: always returns 3 parts.
print("k=v=w".partition("="))    # ('k', '=', 'v=w')

# rpartition(sep): 3 parts at last match
print("k=v=w".rpartition("="))   # ('k=v', '=', 'w')

# join(list): list to string
print("-".join(["a", "b"]))      # a-b

# === 7. PADDING AND LAYOUT ===
# Align columns in console reports, or pad IDs to a fixed width.
# center(width, fill)
print("hi".center(6, "*"))   # **hi**

# ljust(width, fill): pad on the right
print("hi".ljust(5, "."))    # hi...

# rjust(width, fill): pad on the left
print("hi".rjust(5, "."))    # ...hi

# zfill(width): pad with zeros
print("-7".zfill(4))         # -007

# expandtabs(n): tabs to spaces
print("a\tb".expandtabs(4))  # a   b

# === 8. FORMAT AND ENCODE ===
# format() fills a template defined earlier; encode() makes bytes for files or
# networks.
# format(): fill {} placeholders
print("{} is {age}".format("Sam", age=3))  # Sam is 3

# format_map(dict): fill from a dict
print("{n}!".format_map({"n": "Hi"}))      # Hi!

# encode(): string to bytes
print("é".encode("utf-8"))                 # b'\xc3\xa9'

# === 9. FORMAT SPECIFIERS {value:spec} ===
# Control how a value looks (decimals, width, alignment) without changing the
# value.
# Order: [fill][align][sign][#][0][width][,][.precision][type]
pi, big = 3.14159, 1234567.891
# .2f: 2 decimal places
print(f"{pi:.2f}")          # 3.14

# , or _ : thousands separator
print(f"{big:,.2f}")        # 1,234,567.89
print(f"{1000000:_}")       # 1_000_000

# .1%: percentage
print(f"{0.256:.1%}")       # 25.6%

# e: scientific notation
print(f"{big:.2e}")         # 1.23e+06

# g: significant digits
print(f"{pi:.3g}")          # 3.14

# d with width, 0 pads with zeros
print(f"{42:05d}")          # 00042

# < > ^ : left, right, center
print(f"[{'hi':<6}]")       # [hi    ]
print(f"[{'hi':>6}]")       # [    hi]
print(f"[{'hi':^6}]")       # [  hi  ]

# fill character before the align sign
print(f"{'hi':*^6}")        # **hi**

# + : always show the sign
print(f"{5:+d}")            # +5

# b, o, x, X: binary, octal, hex
print(f"{10:b} {8:o} {255:x} {255:X}")  # 1010 10 ff FF

# #: add the base prefix
print(f"{255:#x}")          # 0xff

# .3: cut a string
print(f"{'Python':.3}")     # Pyt

# width and precision from variables
w, p = 8, 3
print(f"[{pi:{w}.{p}f}]")   # [   3.142]

# =: show name and value (3.8+)
print(f"{pi=:.2f}")         # pi=3.14

# !r: show with quotes (repr)
print(f"{'a'!r}")           # 'a'

# {{ }}: literal braces
print(f"{{x}}")             # {x}

# same specs work with format()
print("{:.2f}".format(pi))  # 3.14

# dates use their own codes
from datetime import date
print(f"{date(2026, 1, 5):%d/%m/%Y}")   # 05/01/2026

# === 10. GOTCHAS ===
# To remove an exact word, use removeprefix() or removesuffix().
# strip() removes any of the characters, not the word
print("test_set".lstrip("test_"))  # (empty)
