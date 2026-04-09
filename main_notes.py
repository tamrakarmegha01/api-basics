# # You can find the initail levels of building API in one note

# #LEVEL-1 -> basic CRUD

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



# #LEVEL-2 -> add id in post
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


#LEVEL-3 -> Use Pydantic( most imp) stop using dict

from fastapi import FastAPI
from pydantic import BaseModel


class Task(BaseModel):
    title: str
    completed: bool = False

app = FastAPI()

tasks = []

@app.get("/health")
def health():
    return {"status": "OK"}


@app.post("/tasks")
def create_task(task: Task):
    task_dict = task.dict()
    tasks.append(task_dict)
    return task_dict

@app.get("/tasks")
def get_tasks():
    return tasks



