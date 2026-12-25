# Python Polymorphism:
# Polymorphism is often used in class methods.where we can have multiple classes with the 
# same method name.



class Car:
    def __init__(self,name):
        self.name = name

    def move(self):
        print("drive")

class Boat:
    def __init__(self,name):
        self.name = name

    def move(self):
        print("Sail")

class Plane:
    def __init__(self,name):
        self.name = name

    def move(self):
        print("Fly")

c1 = Car("audi")
b1 = Boat("Touring 20")
p1 = Plane("Boeing 747")

for x in (c1,b1,p1):
    x.move()