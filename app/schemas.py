'''
schemas.py (Pydantic Models ONLY)

	•	Defines API input/output
	•	Used for validation
	•	No logic here
'''
from pydantic import BaseModel

class Task(BaseModel):
    title: str
    completed: bool = False

class TaskResponse(Task):
    task_id: int

