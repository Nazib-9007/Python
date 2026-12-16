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
    def __init__(self, fullName, marks):
        self.fullName = fullName
        self.marks = marks
        print(fullName)
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print(sum/3)
s1 = Std("John Doe", [100, 200, 300]);
s1.get_avg()

class Static:
    def __init__(self):
        print("Non Static method!");

    @staticmethod
    def show():
        print("Static Method. Using @staticmethod special character")
St1 = Static()
St1.show()