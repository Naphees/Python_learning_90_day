from dbConfig import db
from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

# config BaseModel
class User(BaseModel):
    name:str
    password:str
    email:str

# get all user
@app.get('/')
def get_users():
    cursor = db.curson(dictionary=True)
    cursor.execute(" ")