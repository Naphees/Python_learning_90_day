# Lambda function:
# A lambda function is a small anonymous function.A lambda function can take
# any arugments but only have one expression


# Syntax
#  lambda arguments : expression

# example:
x = lambda a : 5 + a
print(x(4)) # 9
# multiple arguments
x = lambda a,b,c : a*b*c
print(x(2,3,4))# 24