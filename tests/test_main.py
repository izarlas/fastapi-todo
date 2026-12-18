import pytest
from fastapi import status
from fastapi.testclient import TestClient
from pydantic import TypeAdapter

import main
from main import api
from schemas.priority import Priority
from schemas.todo import Todo, TodoCreate, TodoFullUpdate, TodoPartialUpdate

client = TestClient(api)
TODOS_BASE_API_URL = "/api/todos"
full_update_todo = TodoFullUpdate(
    name="Swimming",
    description="Go swim in the sea",
    priority=Priority.LOW,
)
partial_update_todo = TodoPartialUpdate(
    name="Updated name",
)
not_found_todo_id = 10000
mock_todos: dict[int, Todo] = {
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

todo_list_adapter = TypeAdapter(list[Todo])


@pytest.fixture(autouse=True)
def reset_todos(monkeypatch):
    monkeypatch.setattr(
        main,
        "todos",
        {todo_id: todo.model_copy() for todo_id, todo in mock_todos.items()},
    )


def test_get_todo_returns_all_todos():
    response = client.get(TODOS_BASE_API_URL)

    assert response.status_code == status.HTTP_200_OK
    returned_todos = todo_list_adapter.validate_python(response.json())
    assert returned_todos == (list(mock_todos.values()))


def test_get_todo_by_id_when_todo_exists():
    todo_id = 1
    response = client.get(f"{TODOS_BASE_API_URL}/{todo_id}")

    assert response.status_code == status.HTTP_200_OK
    returned_todo = Todo.model_validate(response.json())
    assert returned_todo == mock_todos[todo_id]


def test_get_todo_by_it_returns_not_found_status():
    response = client.get(f"{TODOS_BASE_API_URL}/{not_found_todo_id}")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}


def test_create_todo_creates_and_returns_new_todo():
    new_todo = TodoCreate(
        name="Hiking",
        description="Go hike with friends",
        priority=Priority.LOW,
    )
    response = client.post(TODOS_BASE_API_URL, json=new_todo.model_dump(mode="json"))

    assert response.status_code == status.HTTP_201_CREATED
    created_todo = Todo.model_validate(response.json())
    assert created_todo == Todo(id=len(mock_todos), **new_todo.model_dump())


def test_partial_todo_update_updates_todo_prop_and_returns_updated_todo():
    todo_id = 1
    response = client.patch(
        f"{TODOS_BASE_API_URL}/{todo_id}",
        json=partial_update_todo.model_dump(mode="json", exclude_unset=True),
    )

    assert response.status_code == status.HTTP_200_OK
    returned_todo = Todo.model_validate(response.json())
    expected_updated_todo = mock_todos[todo_id].model_copy(
        update=partial_update_todo.model_dump(exclude_unset=True),
    )
    assert returned_todo == expected_updated_todo


def test_partial_todo_update_returns_not_found_status_when_todo_does_not_exist():
    response = client.patch(
        f"{TODOS_BASE_API_URL}/{not_found_todo_id}",
        json=partial_update_todo.model_dump(mode="json", exclude_unset=True),
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}


def test_update_todo_updates_todo_and_returns_the_updated_todo():
    todo_id = 1
    response = client.put(
        f"{TODOS_BASE_API_URL}/{todo_id}",
        json=full_update_todo.model_dump(mode="json"),
    )

    assert response.status_code == status.HTTP_200_OK
    returned_todo = Todo.model_validate(response.json())
    assert returned_todo == Todo(id=todo_id, **full_update_todo.model_dump())


def test_update_todo_returns_not_found_status_when_todo_does_not_exist():
    response = client.put(
        f"{TODOS_BASE_API_URL}/{not_found_todo_id}",
        json=full_update_todo.model_dump(mode="json"),
    )

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}


def test_delete_todo_deletes_found_todo_and_returns_the_remaining_todos():
    todo_id = 1
    response = client.delete(f"{TODOS_BASE_API_URL}/{todo_id}")

    assert response.status_code == status.HTTP_200_OK
    returned_todos = todo_list_adapter.validate_python(response.json())
    expected_remaining_todos = [
        todo for mock_todo_id, todo in mock_todos.items() if mock_todo_id != todo_id
    ]
    assert returned_todos == expected_remaining_todos


def test_delete_todo_returns_not_found_status_when_todo_does_not_exist():
    response = client.delete(f"{TODOS_BASE_API_URL}/{not_found_todo_id}")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}
