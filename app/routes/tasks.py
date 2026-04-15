from fastapi import APIRouter, HTTPException
from app.schemas import Task, TaskResponse
from app.services import task_service
from fastapi import Depends
from sqlalchemy.orm import Session
from app.db.database import get_db


router = APIRouter()

#Health
@router.get("/health")
def health_check():
    return {"status": "OK"}


@router.get("/tasks", response_model=list[TaskResponse])
def get_all_tasks(db: Session = Depends(get_db)):
    return task_service.get_all_tasks(db)


@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task_by_id(task_id: int, db: Session = Depends(get_db)):
    task = task_service.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not Found")
    return task


@router.post("/tasks", response_model=TaskResponse)
def create_task(task: Task, db: Session = Depends(get_db)):
    return task_service.create_task(db, task)


@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updated: Task, db: Session = Depends(get_db)):
    task = task_service.update_task(db, task_id, updated)
    if not task:
        raise HTTPException(status_code=404, detail="Task Not found")
    return task


@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    success = task_service.delete_tasks(db, task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not Found")
    return {"message": "Deleted", "task_id": task_id}
    