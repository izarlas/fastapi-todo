from fastapi import APIRouter, FastAPI, HTTPException, status

from schemas.priority import Priority
from schemas.todo import Todo, TodoCreate, TodoFullUpdate, TodoPartialUpdate

router = APIRouter(prefix="/api/todos", tags=["Todo API"])
api = FastAPI()

# Mock to be replaced with real db data later
todos: dict[int, Todo] = {
    0: Todo(
        id=0,
        name="Read",
        description="Read 10 pages a of a book day",
        priority=Priority.LOW,
    ),
    1: Todo(
        id=1,
        name="Sports",
        description="Go lift weights or run",
        priority=Priority.HIGH,
    ),
    2: Todo(
        id=2,
        name="Cook",
        description="Cook healthy meals at least a few times a week",
        priority=Priority.MEDIUM,
    ),
    3: Todo(
        id=3,
        name="Study",
        description="Spend a least half an hour studying a day",
        priority=Priority.HIGH,
    ),
}


@router.get("", response_model=list[Todo], status_code=status.HTTP_200_OK)
def get_todos():
    return list(todos.values())


@router.get("/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    found_todo = todos.get(todo_id)

    if found_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found!",
        )

    return found_todo


@router.post("", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    new_id = len(todos)
    new_todo = Todo(id=new_id, **todo.model_dump())
    todos[new_id] = new_todo

    return new_todo


@router.patch("/{todo_id}", response_model=Todo)
def partial_update_todo(todo_id: int, props_to_update: TodoPartialUpdate):
    found_todo = todos.get(todo_id)

    if found_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found!",
        )

    update_todo_props = props_to_update.model_dump(exclude_unset=True)
    partial_updated_todo = found_todo.model_copy(update=update_todo_props)
    todos[todo_id] = partial_updated_todo

    return partial_updated_todo


@router.put("/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, updated_todo: TodoFullUpdate):
    found_todo = todos.get(todo_id)

    if found_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found!",
        )

    replaced_todo = Todo(id=todo_id, **updated_todo.model_dump())
    todos[todo_id] = replaced_todo

    return replaced_todo


@router.delete("/{todo_id}", response_model=list[Todo])
def delete_todo(
    todo_id: int,
):
    found_todo = todos.get(todo_id)

    if found_todo is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with id {todo_id} not found!",
        )

    del todos[todo_id]

    return list(todos.values())


api.include_router(router)
