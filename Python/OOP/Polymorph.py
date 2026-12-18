class Complex:

    def __init__(self, real, img):
        self.real = real
        self.img = img
    
    def showNumber(self):
        print(self.real,'i +', self.img, 'j')
    
    # def add(self, num2):
    #     newReal = self.real + num2.real
    #     newImg = self.img + num2.img
    #     return Complex(newReal, newImg)

    def __add__(self, num2): #Dunder function--> means double underscore function...
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)

num = Complex(1,3)
num.showNumber()

numBer = Complex(4,5)
numBer.showNumber()

# num3 = num.add(numBer)
# num3.showNumber()

num3 = num + numBer
num3.showNumber()

# Practise problem...

import math
class Circle:
    def __init__(self, redius):
        self.r = redius
    def area(self):
        return  math.pi * self.r*2
    def diameter(self):
        return 2 * math.pi * self.r*2
circle = Circle(5)
print(circle.area())
print(circle.diameter())

class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showDetails(self):
        print(f"Employee role: {self.role}")
        print(f"Employee department: {self.dept}")
        print(f"Employee salary: {self.salary}")
class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Software Engineer", "IT", 40000)
    def display(self):
        print(f"Employee Name: {self.name}")
        print(f"Employee Age: {self.age}")
        super().showDetails()

emp1 = Engineer("John Doe", 25)
emp1.display()

class Order:

    def __init__(self, item, price):
        self.item = item
        self.price = price

    def  __gt__(self, odr):
        return self.price > odr.price
order1 = Order ("Chips", 20)
order2 = Order("Water", 15)
print(order1 > order2)