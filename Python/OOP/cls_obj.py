class Myclass:
    id = 10
    name = 'John Doe'
    age = 25
    print(f'Name: {name}, Age: {age} and Id:{id}');
mycls = Myclass()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        return f"Hello, my name is {self.name}";
p1 = Person("John", 36)
print(p1.greet())