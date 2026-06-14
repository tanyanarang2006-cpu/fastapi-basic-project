from fastapi import FastAPI

app = FastAPI()

#decerator
@app.get("/")#this makes it related to fastapi
def root():
    return {"message": "welcome to my api!!!!"}

@app.get("/posts")
def get_post():
    return {"data":"this is your data"}

@app.post("/createposts")
def create_post():
    return {"message":"succsssful"}


@app.post("/secondpost")
def create_post(post: dict):
    return {"data": post}        