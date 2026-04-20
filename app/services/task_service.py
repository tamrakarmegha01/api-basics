#	This is the business logic layer

from app.db.models import TaskModel
import app.db.models as m
print(dir(m))


def get_all_tasks(db):
    return db.query(TaskModel).all()


def create_task(db, task):
    db_task = TaskModel(title=task.title, completed=task.completed)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_task(db, task_id):
    return db.query(TaskModel).filter(TaskModel.id == task_id).first()


def update_task(db, task_id, updated):
    task = get_task(db, task_id)
    if task:
            task.title = updated.title
            task.completed = updated.completed
            db.commit()
            return task
    return None


def delete_task(db, task_id):
    task = get_task(db, task_id)
    if task:
        db.delete(task)
        db.commit()
        return True
    return False



