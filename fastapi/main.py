from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

@app.get("/")
def Home():
    return {"message":"Welcome, My Dear friends"}

@app.get("/users")
def get_users():
    return {
        "message":"Get all users"
    }

class User(BaseModel):
    name:str
    age:int


@app.post("/users")
def create_user(user:User):
    return {
        "message":"User created",
        "data":user
    }

@app.put("/users/{user_id}")
def update_user(user_id:int, user:User):
    return {
        "message":"User completely updated",
        "id":user_id,
        "data":user
    }


class UserPatch(BaseModel):
    name:str | None = None
    age :int | None = None

@app.patch("/user/{user_id}")
def patch_user(user_id:int , user:UserPatch):
    return {
        "message":"User partially updated"
    }


@app.delete("/user/{user_id}")
def delete_user(user_id:int):
    return {
        "message":"User deleted",
        "user_id":user_id
    }


@app.head("/users")
def head_users():
    return None

@app.options("/users")
def options_users():
    return {
        "methods":["GET","POST","PATCH","PUT","DELETE"]
    }