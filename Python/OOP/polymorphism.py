# Polymorphism
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def move(self):
        print('Car is moving!');

class Boat:
    def __init__(self, model, brand):
        self.brand = brand
        self.model = model
    def move(self):
        print('Sail');

class Plain:
    def __init__(self, model, brand):
        self.brand = brand
        self.model = model
    def move(self):
        print('Flying');

car = Car('Toyota', 'X_S203')

boat = Boat("Ibiza", "Touring 20")

plain = Plain("Boeing", "747")

for out in car, boat, plain:
    out.move();

# Code Challenge
class Cat:
	def sound(self):
		print("Meow")

class Fox:
     def sound(self):
          print("Wa-pa-pa-pa-pa-pow!")

c1 = Cat()
f1 = Fox()
for idx in c1, f1:
     idx.sound()