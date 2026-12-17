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