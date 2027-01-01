"""
TOPIC: Regular expressions (re)
WHAT:  Patterns for text
USE:   Search, validate, extract, replace

A pattern describes what text looks like, not the exact text.
Use for IDs, dates or log lines. For fixed text, "in" or str methods are
simpler.
"""
import re

# === 1. PATTERN SYNTAX ===
# Building blocks you combine to describe the text.
# . any char    \d digit    \w letter/digit/_    \s space
# ^ start       $ end       [abc] set            [^abc] not in set
# * 0+          + 1+        ? 0 or 1             {2,4} range
# a|b either    ( ) group   (?P<n> ) named group *? +? lazy
s = "id=42, id=7"

# === 2. SEARCH ===
# search finds anywhere, fullmatch validates a whole value, findall extracts
# all.
# search(): first match anywhere
print(re.search(r"\d+", s).group())      # 42

# match(): only at the start
print(re.match(r"\d+", s))               # None

# fullmatch(): the whole string
print(bool(re.fullmatch(r"\d{3}", "123")))  # True

# findall(): list of matches
print(re.findall(r"\d+", s))             # ['42', '7']

# finditer(): match objects
print([m.start() for m in re.finditer(r"id", s)])  # [0, 7]

# === 3. CHANGE ===
# Mask or reformat data, e.g. hide passwords in logs.
# sub(): replace
print(re.sub(r"\d+", "X", s))            # id=X, id=X

# subn(): replace and count
print(re.subn(r"\d", "X", "a1b2"))       # ('aXbX', 2)

# split(): split by pattern
print(re.split(r"[,;]\s*", "a, b;c"))    # ['a', 'b', 'c']

# === 4. OTHER FUNCTIONS ===
# compile names a pattern you reuse; escape is for user text inside a pattern.
# compile(): reuse a pattern
num = re.compile(r"\d+")
print(num.findall(s))                    # ['42', '7']

# escape(): treat text literally
print(re.escape("a.b"))                  # a\.b

# purge(): clear the pattern cache
re.purge()

# === 5. MATCH OBJECT ===
# Brackets in a pattern capture parts, so you can pull out just the value.
m = re.search(r"(?P<key>\w+)=(\d+)", s)

# group(), groups(), groupdict()
print(m.group(0), m.group("key"))        # id=42 id
print(m.groups())                        # ('id', '42')
print(m.groupdict())                     # {'key': 'id'}

# start(), end(), span()
print(m.start(), m.end(), m.span())      # 0 5 (0, 5)

# expand(): fill a template
print(m.expand(r"\2 \1"))                # 42 id

# === 6. FLAGS ===
# Change how matching behaves, e.g. ignore case.
# IGNORECASE, MULTILINE, DOTALL, VERBOSE
print(re.findall("a", "aA", re.IGNORECASE))  # ['a', 'A']
print(re.findall(r"^\w", "a\nb", re.MULTILINE))  # ['a', 'b']

# === 7. GOTCHAS ===
# Use raw strings r"..."; search() can return None
