# None :- None is a special constant in Python that represents the absence
# of a value
x = None
print(x)

print(type(x)) # <class Nonetype>

# comparing None
result = None
if result is None:
    print("No result")



# None default value False
print(bool(None)) # False


# A function without a return statement return None

def myfun():
    x = 5

x = myfun()
print(x) # None