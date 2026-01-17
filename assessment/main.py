from fastapi import FastAPI
from database.db import Base, engine
from routes.sms import router as task_router
Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(task_router)
