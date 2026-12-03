from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


# users data
users = [
    {
        "id":1,
        "name":"Sigma"
    },
    {
        "id":2,
        "name":"Alfa"
    },
    {
        "id":3,
        "name":"Gama"
    }
]



# input validation 
class User(BaseModel):
    name: str

# api endpoint
# get all users
@app.get("/users")
def all_users():
    return users

# get one users
@app.get("/users/{user_id}")
def get_user(user_id:int):
    for user in users:
        if user["id"] == user_id:
            return user
    return {"message":"User not found"}

# add new user
@app.post("/users")
def create_user(user:User):
    new_user ={
        "id":len(users) + 1,
        "name":user.name
    }
    users.append(new_user)
    return {
        "message":"User created",
         "user":new_user
    }

# Update users
@app.put("/users/{user_id}")
def update_user(user_id:int, user:User):
    for item in users:
        if item["id"] == user_id:
            item["name"] = user.name
            return {
                "message":"User Updated Successfully!",
                
            }
    return {
        "message":"User not found"
    }

## delete specific user
@app.delete("/user/{user_id}")
def delete_user(user_id:int):
    for user in users:
        if user["id"] == user_id:
            users.remove(user)
            return {
                "message":"User Deleted Successfully!"
            }
    return {
        "message":"User Not found!"
    }