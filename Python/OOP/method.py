# delete keyword...
class Std:
    def  __init__(self, name):
        self.name = name
        print(f"Student  name is: {self.name}")
s1 = Std("John Doe")
del s1
# print(s1)

# private method...
class Person:
    def __init__(self):
        print("This is constructor")
    __person = "John Doe"

    def __show(self):
        print(self.__person)

    def welcome(self):
        self.__show()
p1 = Person()
p1.__show()
p1.welcome()

#Inheritance...
class Car:
    brand = "Toyota"
    @staticmethod
    def start():
        print("Car Starting...")

    @staticmethod
    def stop():
        print("Car Stoped!")

class ToyotaCar(Car):
    def __init__(self, model, year):
        self.model = model
        self.year = year
    def display(self):
        self.start()
        print(f"Car model, brand and year: {self.brand}, {self.model}, {self.year}")
        self.stop()
car1 = ToyotaCar("XYZ123", 2026)
car1.display()