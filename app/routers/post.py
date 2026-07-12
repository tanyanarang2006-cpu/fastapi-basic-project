
from ..import models,schemas,utils
from typing import List
from sqlalchemy.orm import Session
from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from ..databse import get_db

router=APIRouter(prefix="/posts",tags=['posts'])

@router.get("/",response_model=List[schemas.postresponse])
def get_post(db:Session=Depends(get_db)):
    # cursor.execute(""" select * from posts""")
    # posts=cursor.fetchall()
    posts=db.query(models.Post).all()
    return posts
    

#crud operations
@router.post("/",status_code=status.HTTP_201_CREATED,response_model=schemas.postresponse)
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





@router.get("/{id}")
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
@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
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
@router.put("/{id}")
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