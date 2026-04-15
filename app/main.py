from fastapi import FastAPI
from app.routes import tasks

from app.db.database import SessionLocal, engine, Base
from app.db import models

Base.metadata.create_all(bind=engine)
app = FastAPI()

app.include_router(tasks.router)


        