"""
TOPIC: Classes
WHAT:  Blueprint for objects with data and methods
USE:   Grouping state with behavior

A class is the template, an object is one copy with its own data. self means
"this object".
QA example: a page object holds a page's locators and actions.
"""
from dataclasses import dataclass

# === 1. CLASS ===
# Use when data and the actions on it belong together.
class Dog:
    species = "canine"              # shared by all dogs

    def __init__(self, name):
        self.name = name            # per object
        self._tricks = []           # _ means internal

    # instance method: uses self
    def learn(self, trick):
        self._tricks.append(trick)

    # property: read like an attribute
    # Exposes a value safely: it can be read but not replaced here.
    @property
    def tricks(self):
        return tuple(self._tricks)

    # class method: alternative constructor
    # Another way to create an object, e.g. from a config file.
    @classmethod
    def unnamed(cls):
        return cls("?")

    # static method: needs no self or cls
    # A helper that belongs to the class but uses none of its data.
    @staticmethod
    def sound():
        return "woof"

    # __str__: text shown by print()
    def __str__(self):
        return f"Dog({self.name})"

d = Dog("Rex")
d.learn("sit")
print(d)                            # Dog(Rex)
print(d.tricks, d.species)          # ('sit',) canine
print(Dog.unnamed().name, Dog.sound())  # ? woof

# === 2. DATACLASS (less boilerplate) ===
# For objects that mainly hold data, e.g. a test user. It writes __init__ for
# you.
@dataclass
class Point:
    x: int
    y: int = 0
print(Point(1))                     # Point(x=1, y=0)
print(Point(1) == Point(1, 0))      # True

# === 3. GOTCHAS ===
# Create lists inside __init__ instead.
# A list as a class attribute is shared by all objects
