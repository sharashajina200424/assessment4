from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer,String
from database.db import engine
Base = declarative_base()
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer,primary_key = True)
    name = Column(String,nullable = False)
    email = Column(String,nullable = False)
    password = Column(String)
class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer,primary_key = True)
    title = Column(String,nullable = False)
    describtion = Column(String)
    due_date = Column(String)
    priority = Column(String,default = 'Low')
    status = Column(String, default="Pending")
Base.metadata.create_all(bind = engine)