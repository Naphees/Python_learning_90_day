from functools import reduce
# map , filter, reduce, sorted method in python
# 1. map() method apply a function to every elements
numbers  = [1,2,3,4,5]
print("Map() example")
result = map(lambda x : x *2, numbers)
print(list(result))


# 2. filter() : select items based on condition
print("filter() example")
result = filter(lambda x: x % 2 == 0, numbers)
print(list(result))

# 3. reduce() : repeatedly combines values to produceone final value
# we need to import  it :
# from fuctools  import reduce

print("reduce() example")
result = reduce(lambda a,b : a +b ,numbers)
print(result)


# 4. sorted() : is used to sort data in ascending or descending order
numbers = [4,3,2,44,2,3,0,2]

# asending order
print("sorted() example")
print(sorted(numbers))

# descending order
print(sorted(numbers,reverse=True))

# string sort
names = ["Sigma","Alfa","beta","TatTa","kin"]
print(sorted(names))
print(sorted(names,key=len))