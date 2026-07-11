from pydantic import BaseModel,ConfigDict,EmailStr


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
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    email:EmailStr
    password:str

class UserOut(BaseModel):
    id:int
    email:EmailStr
    model_config = ConfigDict(from_attributes=True)
