from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

task_id = 1
tasks = []

@app.get("/health")
def health_check():
    return {"Status": "OK"}


@app.get("/tasks")
def get_all_tasks():
    return tasks


@app.get("/tasks/{id}")
def get_tasks_by_id(id: int):
    for t in tasks:
        if t["id"] == id:
            return t
    return {"error": "Not Found"}


@app.post("/tasks")
def create_new_task(task: dict):
    global task_id
    task["id"] = task_id
    tasks.append(task)
    task_id += 1
    return (f"task: {task_id} created")
