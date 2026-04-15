'''
* Why SQLite first?
✔ No setup needed
✔ Easy learning
✔ Later switch to PostgreSQL
'''

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()

# this gives db connection per request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()