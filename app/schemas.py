from pydantic import BaseModel,ConfigDict,EmailStr
from datetime import datetime

class postbase(BaseModel):
    title:str
    content:str
    published:bool=True

class postcreate(postbase):
    pass 

class postresponse(BaseModel):
    title:str
    content:str
    published:bool=True
    created_at:datetime
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    email:EmailStr
    password:str
    

class UserOut(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime
    model_config = ConfigDict(from_attributes=True)

class userfetch(BaseModel):
    id:int
    created_at:datetime
    
