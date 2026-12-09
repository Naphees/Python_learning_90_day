# try block lets we test a block of code for errors
# The except we  handle error
# else  block let we executed code when there is no error
# finally block lets we execute code , regardless of the result
# of the try and except blocks

# 1. exmample
try:
    print(x)
except:
    print("Something went wrong")


# 2. Example
try:
    print("Hello")
except:
    print("Something went wrong")
else:
    print("Nothing went wrong")

# 3. Example
try:
    print(x)
except:
    print("Something went wrong")
finally:
    print("the try - except is finished")

# Raise an error when condtion is false
# use raise keyword
x  = -1
if x < 0:
    raise Exception("Sorry , no number below zero")