from sqlalchemy.orm import Session
from fastapi import APIRouter,Depends
from database.db import SessionLocal
from database.db import get_db
from services.sms import signup_user,login_user,create_tasks,show_tasks,update_task,delete_task
from models.schema import Signup_user,LoginUser,CreateTask,UpdateTask
from fastapi.security import OAuth2PasswordBearer

router=APIRouter()
auth=OAuth2PasswordBearer(tokenUrl="login")

@router.post("/register")
def sign_up_users(data:Signup_user,db:Session=Depends(get_db)):
    return signup_user(data, db)

@router.post("/login")
def login_users(data:LoginUser,db:Session=Depends(get_db)):
    return login_user(data.email,data.password,db)

@router.post("/task")
def create_all_task(data:CreateTask,db:Session=Depends(get_db)):
    return create_tasks(data,db)

@router.get("/get-task")
def get_tasks(db:Session=Depends(get_db),token:str=Depends(auth)):
    return show_tasks(db)

@router.put("/update-task/{task_id}")
def update_task_api(task_id: int,data: UpdateTask,db:Session= Depends(get_db),token:str=Depends(auth)):
    return update_task(task_id, data, db)

@router.delete("/delete-task/{task_id}")
def delete_task_api(task_id: int,db:Session=Depends(get_db),token:str=Depends(auth)):
    return delete_task(task_id,db)
