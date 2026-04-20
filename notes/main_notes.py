# # # You can find the initail levels of building API in one note

# # #LEVEL-1 -> basic CRUD

# from fastapi import FastAPI

# app = FastAPI()

# tasks = []

# @app.get("/health")
# def health():
#     return {"status": "OK"}

# @app.post("/tasks")
# def create(task_data: dict):
#     tasks.append(task_data)
#     return task_data

# @app.get("/tasks")
# def get_tasks():
#     return tasks



# # #LEVEL-2 -> add id in post
# from fastapi import FastAPI

# app = FastAPI()

# tasks = []

# @app.get("/health")
# def health():
#     return {"status": "OK"}

# task_id = 1

# @app.get("/tasks")
# def get_tasks():
#     return tasks

# @app.post("/tasks")
# def create_task(task: dict):
#     global task_id
#     task["id"] = task_id
#     task_id += 1
#     tasks.append(task)
#     return task

# # level up get details by id

# @app.get("/tasks/{id}")
# def get_task(id: int):
#     for t in tasks:
#         if t["id"] == id:
#             return t
#     return {"error": "Not Found"}


# #LEVEL-3 -> Use Pydantic( most imp) stop using dict

# from fastapi import FastAPI
# from pydantic import BaseModel


# class Task(BaseModel):
#     title: str
#     completed: bool = False

# app = FastAPI()

# tasks = []

# @app.get("/health")
# def health():
#     return {"status": "OK"}


# @app.post("/tasks")
# def create_task(task: Task):
#     task_dict = task.dict()
#     tasks.append(task_dict)
#     return task_dict

# @app.get("/tasks")
# def get_tasks():
#     return tasks


# #Level 4: add update, delete

# from fastapi import FastAPI
# from pydantic import BaseModel
# import logging

# # Configure logging
# logging.basicConfig(level=logging.INFO)
# logger = logging.getLogger(__name__)

# app = FastAPI()

# tasks = []
# task_id = 1

# class Task(BaseModel):
#     title: str
#     completed: bool = False

# @app.get("/health")
# def health_check():
#     return {"Status": "OK"}


# @app.get("/tasks")
# def get_all_tasks():
#     return tasks


# @app.post("/tasks")
# def create_new_task(task: Task):
#     logger.info("Creating a new task")
#     global task_id
#     task_dict = task.model_dump()
#     task_dict["id"] = task_id
#     task_id += 1
#     tasks.append(task_dict)
#     return task_dict


# @app.get("/tasks/{id}")
# def get_task_by_id(id: int):
#     for t in tasks:
#         if t["id"] == id:
#             return t
        
#     return {"error": "Not Found"}

# @app.put("/tasks/{id}")
# def update_task(id: int, updated: Task):
#     for t in tasks:
#         if t["id"] == id:
#             t.update(updated.model_dump())
#             return t
#     return {"error": "Not Found"}


# @app.delete("/tasks/{id}")
# def delete_task(id: int):
#     for t in tasks:
#         if t["id"] == id:
#             tasks.remove(t)
#             return {"message": "Deleted", "id": id}
#     return {"error": "Not Found"}



# ''' 
# ⚠️ 2️⃣ What Needs Improvement (Important) after Level 4

# 🔴 Issue 1: Global Variables

# tasks = []
# task_id = 1

# ❌ Problem:
# 	•	Not scalable
# 	•	Not thread-safe
# 	•	Data lost on restart

# 👉 In real systems → use database

# 🔴 Issue 2: Error Handling

# return {"error": "Not Found"}

# ❌ Not correct for APIs

# 👉 Should return proper HTTP status codes

# 🔴 Issue 3: No Separation of Concerns

# Everything in one file:
# 	•	routes
# 	•	logic
# 	•	models

# 👉 Not scalable

# ⸻

# 🔴 Issue 4: No Validation / Edge Cases
# 	•	Duplicate tasks?
# 	•	Empty title?
# 	•	Invalid input?

# '''


# '''
# we need to separate this code to become production ready

# app/
#  ├── main.py
#  ├── models.py
#  ├── schemas.py
#  ├── routes/
#  │     └── tasks.py
#  ├── services/
#  │     └── task_service.py

# 🧠 First: What is “Separation of Concerns”?

# Right now your file does everything:
# 	•	API routes
# 	•	business logic
# 	•	data model
# 	•	storage

# 👉 In production, we split responsibilities:
# Layer : Responsibility
# routes -> handle HTTP requests
# services -> business logic
# schemas -> request/response validation
# models -> DB structure (later)
# '''
# '''
# I have 


# # Till now
# # Route → Service → Data
# Project Till now: refer this commit: https://github.com/tamrakarmegha01/api-basics/commit/a04db95cc19e93f01e4f1e8322f497788c0c83b8



# #now we'll add sqllite database
# 🧠 1️⃣ WHY We Add Database (Very Important)

# Right now your system:

# task = []

# ❌ Problems:
# 	•	Data lost when app restarts
# 	•	Not scalable
# 	•	Not shared across instances
# 	•	Not production-ready

#     ✅ With Database (now sqllite then PostgreSQL)

# You get:

# ✔ Persistent data
# ✔ Scalable system
# ✔ Multiple users support
# ✔ Real-world backend behavior

# 🧠 2️⃣ WHAT We Are Adding

# We will introduce:

# 🔵 sql Lite

# 👉 Actual database where data is stored

# 🟣 SQLAlchemy

# 👉 Python ORM (Object Relational Mapper)

# 👉 Converts:

# Task(title="abc")
# Flow after this ->

# Request → Route → Service → SQLAlchemy → PostgreSQL


# 🧠 3️⃣ Key Concepts (Must Understand)

# ⸻

# 🟢 ORM (Very Important)

# Instead of writing SQL:

# SELECT * FROM tasks
# we write

# db.query(Task).all()
# cleaner+ safer

# Model vs Schema

# Type -> Purpose
# Schema (Pydantic) ---> API input/output
# Model (SQLAlchemy) ---> Database -> structure

# New Project structure
# app/
#  ├── main.py
#  ├── db/
#  │     ├── database.py
#  │     └── models.py
#  ├── schemas.py
#  ├── routes/
#  │     └── tasks.py
#  ├── services/
#  │     └── task_service.py

# '''

