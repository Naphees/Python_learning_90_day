# range() function returns an immutable sequence of numbers commonly used 
# for looping

# syntax:
# range(start,stop, step)
# example : range(stop) last exclude
x = range(5) # (0,5)
print(x)
print(list(x))

# two arguments
for x in range(1,5):

    print(x)

# 3 agruments
for x in range(1,5,2):
    print(x)