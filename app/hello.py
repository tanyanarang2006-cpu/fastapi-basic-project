from typing import Optional
from random import randrange
from fastapi import FastAPI,Response,status,HTTPException,Depends
from fastapi.params import Body
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
from .routers import post,user

from . import models,schemas,utils
from .databse import engine,SessionLocal,get_db


models.Base.metadata.create_all(bind=engine)
app = FastAPI()


class Post(BaseModel):
    title:str
    content:str
    published: bool=True
    

#connecting to database

try:
    conn=psycopg2.connect(host='localhost',database='fastapi',user='postgres',password='helloworld@25'
                          ,cursor_factory=RealDictCursor)
    cursor=conn.cursor()
    print("database connection successful!!!")

except Exception as error:
    print("failed to connect to the database")
    print(error)

    my_posts={"first post":"hey fam check it out"}

def find_post(id):
    for p in my_posts:
        if p['id']==id:
            return p
        
def find_index_post(id):
   for i,p in enumerate(my_posts):
        if p['id']==id:
             return i
        


app.include_router(post.router)
app.include_router(user.router)




#decerator
@app.get("/")#this makes it related to fastapi
def root():
    return {"message": "welcome to my api!!!!"}






        











    
    
