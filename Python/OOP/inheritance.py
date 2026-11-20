class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class Student(Person):
  def __init__(self, fname, lname):
    super().__init__(fname, lname)

x = Student("Mike", "Olsen")
x.printname()

# Code Challenge:
class Animal:
    def __init__(self, name):
        self.name = name
    def  speak(self):
       print(f"From animal class name: {self.name}");

class Cat(Animal):
   pass

d1 = Cat("Kitty")
d1.speak()