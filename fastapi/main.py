from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def Home():
    return {"message":"Welcome, My Dear friends"}