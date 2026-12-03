# Generators Function
# Generators are functions that can pause and resume thier execution.

# Example : a simple generator function:
def my_generator():
    yield 1
    yield 2
    yield 3
for value in my_generator():
    print(value)

# Note : Insead of using return, generators use the yield keyword
# Unlike return , which terminates the fuction, yield pauses it and can be called
# multiple times

# Example : Generator that yields numbers:
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1
for num in count_up_to(5):
    print(num)