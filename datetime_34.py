# Python  datetime 
# datetime module used to handle  data and time  in python 
import datetime

# print current date and time 
x = datetime.datetime.now()
print(x)

# print day , and year
print(x.year)
print(x.strftime("%A"))



# create our date and time
x = datetime.datetime(2016,6,2)
print(x)