# *args and ** kwargs allow functions to accept an  unknown number of arguments

# * args stards for arbitary agruments 
def myfun(*kids):{
    print(kids)
}
myfun("alfa","beta",1,2,4,5,True,)

# ** kwargs stand for keyword arbitory agrument
def myfun(**kids):
    print(kids)

myfun(name="alfa",age="beta")


# Decorator
def my_decorator(fun):
    def wrapper():
        print("Before Execution")
        fun()
        print("After Execution")
    return wrapper

@my_decorator
def greet():
    print("Hello")


greet()
