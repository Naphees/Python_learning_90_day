# Python Inheritance:-
# Inheritance allows us to difine a class that inherits all the methods and properties
# from another class.


# Example:-  Parent class
class person:
    def __init__(self,name):
        self.name = name

    def printName(self):
        print(f"My name is {self.name}")

p1 = person("Alfa")
p1.printName()


# child class
class student(person):
    pass

s1 = student("Spiderman")
s1.printName()