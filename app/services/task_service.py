#	This is the business logic layer

from app.db import models

tasks = []

task_id = 1

def get_all_tasks(db):
    return db.query(models.TaskModel).all()


def create_task(db, task):
    db_task = models.TaskModel(title=task.title, completed=task.completd)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_task(db, task_id):
    return db.query(models.TaskModel).filter(models.TaskModel.id == task_id).first()


def update_task(db, task_id, updated):
    task = get_task(db, task_id)
    if task:
            task.title = updated.title
            task.completed = updated.completed
            db.commit()
            return task
    return None


def delete_tasks(db, task_id):
    task = get_task(db, task_id)
    if task:
        db.delete(task)
        db.commit()
        return True
    return False



