# Function Recursion:
# It is a technique to call function itself.

# print all number under 5
def underfive(n):
    if n <= 0:
        print("Done")
    else:
        print(n)
        underfive(n - 1)
underfive(5)

# factorial example
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n *  factorial(n - 1)
print(factorial(5))