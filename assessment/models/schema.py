from pydantic import BaseModel
from typing import Optional
class Signup_user(BaseModel):
    name:str
    email:str
    password:str
class LoginUser(BaseModel):
    email:str
    password:str
class CreateTask(BaseModel):
    title:str
    describtion:str
    due_date:str
    priority:Optional[str]=None
class UpdateTask(BaseModel):
    title:str
    description:str
    priority:str
    status:str
