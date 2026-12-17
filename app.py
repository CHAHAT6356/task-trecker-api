
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI()

tasks = []

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]


@app.post("/tasks")
def add_task(task: Task):
    tasks.append(task)
    return {
        "message": "Task added successfully",
        "task": task
    }

@app.get("/tasks")
def get_all_tasks(
    status: Optional[Literal["pending", "in_progress", "completed"]] = None
):
    if status:
        return [task for task in tasks if task.status == status]

    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task.task_id == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


@app.patch("/tasks/{task_id}/status")
def update_task_status(
    task_id: int,
    status: Literal["pending", "in_progress", "completed"]
):
    for task in tasks:
        if task.task_id == task_id:
            task.status = status
            return {
                "message": "Task status updated successfully",
                "task": task
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
