"""
TOPIC: Inheritance
WHAT:  A class reusing another class
USE:   "is a" relationships, e.g. page objects

The child gets the parent's attributes and methods and can add or replace
them.
QA example: BasePage holds shared actions; LoginPage adds login ones.
"""
from abc import ABC, abstractmethod

# === 1. BASE AND CHILD ===
# Put shared code in the parent once. super() calls the parent's version.
class Page:
    def __init__(self, url):
        self.url = url

    def title(self):
        return "page"

class Login(Page):
    def __init__(self):
        super().__init__("/login")    # run the parent setup

    # override
    def title(self):
        return "login " + super().title()

p = Login()
print(p.url, p.title())               # /login login page
print(isinstance(p, Page))            # True
print(issubclass(Login, Page))        # True

# === 2. ABSTRACT BASE CLASS ===
# A contract: every child must implement the method, or it can't be created.
class Shape(ABC):
    @abstractmethod
    def area(self): ...

class Square(Shape):
    def area(self):
        return 4
print(Square().area())                # 4

# === 3. MULTIPLE INHERITANCE ===
# Python searches parents left to right. Use sparingly.
class A:
    def hi(self):
        return "A"

class B:
    def hi(self):
        return "B"

class C(A, B):
    pass
print(C().hi())                       # A

# === 4. GOTCHAS ===
# Call it first in the child's __init__.
# Forgetting super().__init__() skips parent attributes
