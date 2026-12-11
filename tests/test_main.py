from fastapi import status
from fastapi.testclient import TestClient

from main import api

client = TestClient(api)

def test_index_returns_hello_world_message():
    response = client.get("/")
    assert(response.status_code == status.HTTP_200_OK)
    assert(response.json() == {"message": "Hello World"})

def test_f():
    assert(True)