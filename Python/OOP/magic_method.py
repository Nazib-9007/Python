# python  magic methods is __init__() and __str__()
"""
__init__() runs automatically when an object is created, and __str__() runs automatically when the object is printed.
"""
class Person:
    def __init__(self, name):
        self.name = name;

    def __str__(self):
        return f"Person: {self.name}";
p1 = Person("Bob")
print(p1)

# Code Challenge:
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return f"Point({self.x}, {self.y})";
p1 = Point(2,3)
print(p1)