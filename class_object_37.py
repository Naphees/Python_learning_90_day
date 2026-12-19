# class 
class cars:
    x = 5

# object
ob = cars()
print(cars)
# access class property by object
print(ob.x) # 5

# create multiple object
ob1 = cars()
ob2 = cars()

print(ob1.x)
# delete object
del ob2

# pass statement in class
class dev:
    pass
print(dev)