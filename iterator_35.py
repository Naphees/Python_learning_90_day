# Python Iterator
# An iterator is an object that contains a countable number of values.
# which consist of the methods __iter__() and __next__().



# Example
mytuple = ("apple","banana","cherry") # iterable
myit = iter(mytuple)
print(next(myit))
print(next(myit))
print(next(myit))