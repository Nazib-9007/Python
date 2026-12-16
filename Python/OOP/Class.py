class Student:
    def __init__(self):
        print(self)
        print("Adding new student in the class!")
    name = "John Doe"
    age = 20
s1 = Student()
print(s1.name, s1.age)

class Car:
    color = "Red"
    model = "XY123"
    brand = "Mercedes"
car = Car()
print(car.brand, car.color, car.model)
class Std:
    def __init__(self, fullName):
        self.fullName = fullName
        print(fullName)

s1 = Std("John Doe");