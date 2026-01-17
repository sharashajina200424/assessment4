from sqlalchemy.orm import Session
from models.table_schema import User,Task
from models.schema import Signup_user,CreateTask
from passlib.hash import argon2
from auth.auth import create_access_token

def signup_user(data:Signup_user,db:Session):
    user = User(name=data.name,email=data.email,password=argon2.hash(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"Message":"Signup Successfully"}

def login_user(email:str,password:str,db:Session):
    user = db.query(User).filter(User.email==email).first()    
    if not user:
        return {"Error":"Invalid User"}
    if not argon2.verify(password,user.password):
        return{"Invalid password"}   
    token = create_access_token({"user_id":user.id})
    return {"message":"Login Successfully","access_token": token,"name":user.name}

def create_tasks(data:CreateTask,db:Session):
    task = Task(title=data.title,describtion=data.describtion,due_date=data.due_date,
                priority=data.priority)
    db.add(task)
    db.commit()
    db.refresh(task)
    return {"Message":"Tasks Created Successfully"}

def show_tasks(db: Session):
    return db.query(Task).order_by(Task.due_date).all()

def update_task(task_id:int, data: UpdateTask, db: Session):
    task=db.query(Task).filter(Task.id == task_id).first()
    if not task:
        return {"message":"Task not found"}
    for key,value in data.dict().items():
        setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return {
        "message":"updated successfully",
        "task": task}
def delete_task(task_id: int,db:Session):
    task=db.query(Task).filter(Task.id==task_id).first()
    if not task:
        return {"message":"Task not found"}
    db.delete(task)
    db.commit()
    return {"message": "deleted successfully"}


