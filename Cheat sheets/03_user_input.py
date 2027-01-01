"""
TOPIC: User input
WHAT:  input() reads a line typed by the user
USE:   Simple command line programs
NOTE:  Run in a terminal; it waits for you to type

The program pauses until Enter is pressed. Used for small scripts and tools.
Automated tests can't type, so pass values as arguments or environment
variables there.
"""

# === 1. BASIC (always returns a string) ===
# Ask the user for a value while the program runs.
name = input("Name: ")
print(f"Hi {name}")

# === 2. CONVERT AND VALIDATE ===
# Users type anything, so loop until the value is valid instead of crashing.
while True:
    try:
        age = int(input("Age: "))
        break
    except ValueError:
        print("Enter a whole number")
print(age + 1)

# === 3. SEVERAL VALUES AT ONCE ===
# split() breaks the line into words, then each one is converted.
nums = [int(x) for x in input("Numbers, space separated: ").split()]
print(sum(nums))

# === 4. YES / NO ===
# strip() and lower() make " Y " and "y" count the same.
ok = input("Continue? (y/n): ").strip().lower() == "y"
print(ok)

# === 5. GOTCHAS ===
# "5" + "5" is "55": convert before doing math
