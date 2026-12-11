from dbConfig import db
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

# config BaseModelda
class User(BaseModel):
    name:str
    password:str
    email:str
    mobile:str

# get all user
@app.get('/')
def get_users():
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    cursor.close()
    
    print(users)
    return users

@app.get('/{id}')
def get_specific_user(id:int):
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE id = %s",(id,))
    user = cursor.fetchone()
    cursor.close()
    

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User not found!"
        )
    print(user)
    return user

@app.post("/")
def insert_new_user(user:User):
    cursor = db.cursor(dictionary=True)
    query = """
        INSERT INTO users(name,password,email,mobile)
        VALUES(%s,%s,%s,%s)
    """
    values = [
        user.name,
        user.password,
        user.email,
        user.mobile
    ]
    cursor.execute(query,values)
    db.commit()
    new_user_id = cursor.lastrowid
    cursor.close()
    
    return {
        "message":"User created",
        "id":new_user_id
    }

@app.put('/')
def update_user(id:int,user:User):
    try:
        cursor = db.cursor(dictionary=True)
        query = """
            UPDATE users set name = %s , password = %s, email = %s,
            mobile = %s WHERE id = %s
        """
        values =[
            user.name,
            user.password,
            user.email,
            user.mobile,
            id
        ]
        cursor.execute(query,values)
        db.commit()
        if cursor.rowcount == 0:
            return {
                "message":"User not found!"
            }
        return {
            "message":"User Updated successfully!"
        }
    except Exception as e:
        db.rollback()
        return {
            "message":"Something went wrong!",
            "error":str(e)
        }
    finally:
        cursor.close()



@app.delete('/{id}')
def delete_user(id:int):
    cursor = db.cursor(dictionary=True)
    cursor.execute("DELETE FROM users WHERE id = %s",(id,))
    db.commit()
    if cursor.rowcount == 0:
        raise HTTPException(
            status_code=404,
            detail="User not found"

        )
    cursor.close()
    
    return {
        "message":"User deleted !"
    }