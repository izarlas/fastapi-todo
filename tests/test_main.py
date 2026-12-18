from fastapi import status
from fastapi.testclient import TestClient

from main import api
from schemas.priority import Priority
from schemas.todo import Todo

client = TestClient(api)
TODOS_BASE_API_URL = "/api/todos"
updated_todo = Todo(
    id=1,
    name="Swimming",
    description="Go swim in the sea",
    priority=Priority.LOW,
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


def test_get_todo_returns_all_todos():
    response = client.get(TODOS_BASE_API_URL)

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == (list(mock_todos.values()))
    assert len(response.json()) == 4


def test_get_todo_by_id_when_todo_exists():
    todo_id = 1
    response = client.get(f"{TODOS_BASE_API_URL}/{todo_id}")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == Todo(todo_id, "Sports", "Go lift weights or run", Priority.HIGH)


def test_get_todo_by_it_returns_not_found_status():
    response = client.get(f"{TODOS_BASE_API_URL}/{not_found_todo_id}")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}


def test_create_todo_creates_and_returns_new_todo():
    new_todo = Todo(name="Hiking", description="Go hike with friends", priority=Priority.LOW)
    response = client.post(f"{TODOS_BASE_API_URL}/", json=new_todo)

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {4: new_todo}


def test_partial_todo_update_updates_todo_prop_and_returns_updated_todo():
    todo_id = 1
    # Todo update the props passed as json
    response = client.patch(f"{TODOS_BASE_API_URL}/{todo_id}", json=updated_todo)

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {4: updated_todo}


def test_partial_todo_update_returns_not_found_status_when_todo_does_not_exist():
    # Todo update the props passed as json
    response = client.patch(f"{TODOS_BASE_API_URL}/{not_found_todo_id}", json=updated_todo)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}


def test_update_todo_updates_todo_and_returns_the_updated_todo():
    todo_id = 1
    response = client.put(f"{TODOS_BASE_API_URL}/{todo_id}", json=updated_todo)

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {4: updated_todo}


def test_update_todo_returns_not_found_status_when_todo_does_not_exist():
    response = client.put(f"{TODOS_BASE_API_URL}/{not_found_todo_id}", json=updated_todo)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}


def test_delete_todo_deletes_found_todo_and_returns_the_remaining_todos():
    todo_id = 1
    response = client.delete(f"{TODOS_BASE_API_URL}/{todo_id}")

    assert response.status_code == status.HTTP_200_OK
    # Todo see if we need to initialize todos
    assert response.json() == {4: updated_todo}


def test_delete_todo_returns_not_found_status_when_todo_does_not_exist():
    response = client.delete(f"{TODOS_BASE_API_URL}/{not_found_todo_id}")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_todo_id} not found!"}
