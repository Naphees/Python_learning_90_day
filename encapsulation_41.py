# Python Encapsulation:
# Python Encapsulation is about protecting data inside a class.
# It means keeping data(properties) and methods together in al class.
# While controlling now the data can be accessed from outside the class.

# Private by __ double underscore
# Protected by _ singe underscore
# Public  without underscore

# Example
class Person:
    def __init__(self):
        self.name = "Sigma" # public
        self._role = "Developer" # protected
        self.__income = 500000 # private


p1 = Person()
print(p1.name) # access
print(p1._role) # access
print(p1.__income) # not access , genrate error