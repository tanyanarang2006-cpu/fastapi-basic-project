from typing import Optional
from random import randrange
from fastapi import FastAPI,Response,status,HTTPException,Depends
from fastapi.params import Body
from pydantic import BaseModel
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from . import models,schemas
from .databse import engine,SessionLocal,get_db

pwd_context=CryptContext(schemes=['bcrypt'],deprecated="auto")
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

#decerator
@app.get("/")#this makes it related to fastapi
def root():
    return {"message": "welcome to my api!!!!"}

@app.get("/posts")
def get_post():
    cursor.execute(""" select * from posts""")
    posts=cursor.fetchall()
    print(posts)
    return{"data":posts}
    

#crud operations
@app.post("/posts",status_code=status.HTTP_201_CREATED,response_model=schemas.postresponse)
def create_posts(post:schemas.postcreate,db:Session=Depends(get_db)):
    # cursor.execute("""insert into posts (title,content,published) values (%s,%s,%s) RETURNING *""",
    #                (post.title,post.content,post.published))
    # new_post=cursor.fetchone()
    # conn.commit()

    print(post.model_dump)
    new_post=models.Post(**post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@app.get("/posts/latest")
def get_latest_post():
    post=my_posts[len(my_posts)-1]
    return {"details":post}


@app.get("/posts/{id}")
def get_post(id:int,db:Session=Depends(get_db) ):
    # cursor.execute("select * from posts where id=%s",str(id))
    # post=cursor.fetchone()

    post=db.query(models.Post).filter(models.Post.id==id).first()
    print(post)

    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id:{id} was not found")
    return {"post details":post}

#DELETIONNNNN
@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_posts(id:int,db:Session=Depends(get_db)):
    # cursor.execute("delete from posts where id=%s returning *",(str(id),))
    # deleted_post=cursor.fetchone()
    # conn.commit()

    post=db.query(models.Post).filter(models.Post.id==id)
    if post.first()==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id:{id} does not exist")
    post.delete(synchronize_session=False)
    db.commit()

#updation
@app.put("/posts/{id}")
def update_post(id:int,updated_post:schemas.postcreate,db:Session=Depends(get_db)):
    # cursor.execute("update posts set title=%s,content=%s,published=%s where id=%s returning *",
    #                (post.title,post.content,post.published,str(id)))
    # updated_post=cursor.fetchone()
    # conn.commit()
    post_query=db.query(models.Post).filter(models.Post.id == id)
    post=post_query.first()
    post_query.update(updated_post.model_dump(), synchronize_session=False)
    db.commit()
    if post==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"post with id:{id} not found")
    
    return post_query.first()

@app.post("/users",status_code=status.HTTP_201_CREATED,response_model=schemas.UserOut)
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):
        #hash the password=user.password
        hashed_password=pwd_context.hash(user.password)
        user.password=hashed_password
        new_user=models.User(**user.dict())
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    











    
    
