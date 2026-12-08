# Python Json
import json

# convert json into dictionary
x = '{"name":"Sigma","age":25}'
print(x)
y = json.loads(x)
print(type(y))
print(y)
# print age
print(y['age'])


# convert dict ,list, tuple ,string ,int, float,,true, flase,None into json 
print(json.dumps({"name":"Sigma"})) 
print(json.dumps(["Sigma"]))