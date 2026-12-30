from fastapi import FastAPI, HTTPException, status
from typing import Optional
from pydantic import BaseModel


app = FastAPI(title="Task Manager API")


# ---------------------------------------------------------
# 1. Pydantic Models (Data Validation & Schema)
# ---------------------------------------------------------
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: Optional[bool] = False

class TaskUpdate(BaseModel):
    # All fields optional for PATCH (partial updates)
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class Task(TaskCreate):
    id: int



# Fake in-memory database for demonstration
fake_db: dict[int, Task] = {
    1: Task(id=1, title="Learn FastAPI", description="Build REST endpoints", completed=False),
    2: Task(id=2, title="Test Swagger UI", description="Check /docs", completed=True),
}



# ---------------------------------------------------------
# 2. REST Endpoints
# ---------------------------------------------------------

### GET (All): Retrieve all items (with optional query parameter filtering)
@app.get("/tasks", response_model=list[Task])
def get_all_tasks(completed: Optional[bool]= None):
    tasks = list(fake_db.values())
    if completed is not None:
        return [task for task in tasks if task.completed == completed]
    else:
        return tasks

### GET (Single): Retrieve a specific item by ID
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    if task_id not in fake_db:
        raise HTTPException(status_code=404, detail="Task Not Found")
    return fake_db[task_id]

### POST: Create a new item
@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task_in: TaskCreate):
    new_id = max(fake_db.keys(), default=0) + 1
    new_task = Task(id=new_id, **task_in.model_dump())
    fake_db[new_id] = new_task
    return new_task

### PUT: Completely replace an existing item
@app.put("/tasks/{task_id}", response_model=Task)
def replace_task(task_id: int, task_in:TaskCreate):
    if task_id not in fake_db:
        raise HTTPException(status_code=404, detail="Task Not Found")

    # Overwrites the entire resource with the new payload
    updated_task = Task(id=task_id, **task_in.model_dump())
    fake_db[task_id] = updated_task
    return updated_task

### PATCH: Partially update an existing item
@app.patch("/tasks/{task_id}", response_model=Task)
def update_task_partially(task_id: int, task_in: TaskUpdate):
    if task_id not in fake_db:
            raise HTTPException(status_code=404, detail="Task Not Found")

    stored_task = fake_db[task_id]
    # exclude_unset=True ignores fields that weren't sent in the request
    updated_data = task_in.model_dump(exclude_unset=True)
    # model_copy() is Pydantic v2's built-in method for duplicating a BaseModel instance
    updated_task = stored_task.model_copy(update=updated_data)

    fake_db[task_id] = updated_task
    return updated_task

### Delete: Remove an item
@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    if task_id not in fake_db:
        raise HTTPException(status_code=404, detail="Task Not Found")

    del fake_db[task_id]
    return None # 204 No Content returns an empty body


### running the app:
###  uvicorn <FILE NAME>:app --reload
###
