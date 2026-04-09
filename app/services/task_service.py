#	This is the business logic layer

tasks = []

task_id = 1

def get_all_tasks():
    return tasks

def create_task(task):
    global task_id

    task_dict = task.model_dump()
    task_dict['task_id'] = task_id
    task_id += 1
    tasks.append(task_dict)
    return task_dict

def get_task(task_id):
    for t in tasks:
        if t['task_id'] == task_id:
            return t
    return None


def update_task(task_id, updated):
    for t in tasks:
        if t['task_id'] == task_id:
            t.update(updated.model_dump())
            return t
    return None


def delete_tasks(task_id):
    for t in tasks:
        if t['task_id'] == task_id:
            tasks.remove(t)
            return True
    return False

