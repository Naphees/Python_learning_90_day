class Person:
    def __init__(self,name):
        self.name = name

    def greet(self):
        print(f"Hello, My name is {self.name}")

    def add(self,a,b):
        return  a + b

    def __str__(self):
        return f"{self.name}"


p1 = Person("Alfa")
p1.greet()
print(p1.add(4,5))

print(p1)