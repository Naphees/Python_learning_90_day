# Python Inner Class :
# An inner class is a class defined inside another class.

class Outer:
    def __init__(self):
        self.name = "Outer name"

    class Inner:
        def __init__(self,outer):
            self.name = "Inner name"
            self.outer = outer

        def display(self):
            print(f"Inner class variable {self.name},Outer class variable {self.outer.name}")



outer = Outer()
print(outer.name)

inner = outer.Inner(outer)
print(inner.name)
inner.display()