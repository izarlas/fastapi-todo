from fastapi import status
from fastapi.testclient import TestClient

from main import api

client = TestClient(api)
TODOS_BASE_API_URL = "/api/todos"


def test_index_returns_hello_world_message():
    response = client.get("/")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {"message": "Hello World"}


def test_get_todo_returns_all_todos():
    response = client.get(TODOS_BASE_API_URL)

    assert response.status_code == status.HTTP_200_OK
    assert len(response.json()) > 0


def test_get_todo_by_id_when_todo_exists():
    response = client.get(TODOS_BASE_API_URL + "/1")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == {
        "result": {"id": 1, "name": "Sports", "description": "Go lift weights or run"}
    }


def test_get_todo_by_it_returns_http_exception_and_not_found_status_code():
    not_found_id = 10000
    response = client.get(f"{TODOS_BASE_API_URL}/{not_found_id}")

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.json() == {"detail": f"Todo with id {not_found_id} not found!"}
