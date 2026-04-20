''' This represnts my database table'''

from sqlalchemy import Column, Integer, String, Boolean

from app.db.database import Base

class TaskModel(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    completed = Column(Boolean, default= False)
