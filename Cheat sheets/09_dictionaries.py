"""
TOPIC: Dictionaries
WHAT:  Key -> value pairs, keeps insertion order
USE:   Looking things up by name

Looks up a value by its key very fast. Keys are unique and can't be lists.
This is what JSON objects become: API bodies, config, test data.
"""

# === 1. CREATE AND ACCESS ===
# Use [] when the key must exist.
user = {"name": "Sam", "age": 30}
print(user["name"])                 # Sam
user["city"] = "Oslo"               # add or change

# === 2. ALL METHODS ===
# Read, change and remove entries.
# get(key, default): no error if missing
# Use for optional fields, e.g. in an API response.
print(user.get("job", "none"))      # none

# keys()
print(list(user.keys()))            # ['name', 'age', 'city']

# values()
print(list(user.values()))          # ['Sam', 30, 'Oslo']

# items(): (key, value) pairs
# Use to loop over keys and values together.
print(list(user.items())[0])        # ('name', 'Sam')

# update(other): merge into this dict
# Use to override default settings with custom ones.
user.update({"age": 31})
print(user["age"])                  # 31

# setdefault(key, value): add only if missing
# Handy for grouping: d.setdefault(k, []).append(x)
print(user.setdefault("name", "X")) # Sam

# pop(key): remove and return the value
print(user.pop("city"))             # Oslo

# popitem(): remove and return the last pair
print(user.popitem())               # ('age', 31)

# copy(): shallow copy
other = user.copy()
# clear(): remove everything
other.clear()
print(other)                        # {}
# fromkeys(keys, value): new dict from keys
# Use to start counters or flags for a known list of names.
print(dict.fromkeys(["a", "b"], 0)) # {'a': 0, 'b': 0}

# === 3. COMMON PATTERNS ===
# "in" checks keys only; | merges into a new dict.
for key, value in user.items():
    print(key, value)               # name Sam
print("name" in user)               # True
print({"a": 1} | {"b": 2})          # {'a': 1, 'b': 2}

# === 4. GOTCHAS ===
# user["missing"] raises KeyError; use get()
# fromkeys() with a list shares ONE list between all keys
d = dict.fromkeys("ab", [])
d["a"].append(1)
print(d)                            # {'a': [1], 'b': [1]}
