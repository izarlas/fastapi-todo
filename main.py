from fastapi import FastAPI, HTTPException

api = FastAPI()

# Mock to be replaced with real db data later
todos = {
    0: {"name": "Read", "description": "Read 10 pages a day"},
    1: {"name": "Sports", "description": "Go lift weights or run"},
    2: {"name": "Cook", "description": "Cook healthy meals at least a few times a week"},
    3: {"name": "Study", "description": "Spend a least half an hour studying a day"},
}


@api.get("/")
def index():
    return {"message": "Hello World"}


@api.get("/api/todos")
def get_todos():
    return {"results": todos}


@api.get("/api/todos/{todo_id}")
def get_todo(todo_id: int):
    todo = todos.get(todo_id)

    if todo is None:
        raise HTTPException(status_code=404, detail=f"Todo with id {todo_id} not found!")

    return {"result": {"id": todo_id, **todo}}
