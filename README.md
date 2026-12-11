# FastAPI Todo

This is a quick course in FastAPI which should implement:

- Basic API endpoints to CRUD over a TODO list
- SQL Alchemy for Sql Database ORM
- Tests using pytest

## How to run it

Install python dependencies using `python3 -m pip install -r requirements.txt`

Use `fastapi dev main.py` that will start the server and swagger docs. For port forwarding use the flag `--port` and specify the port

- Server URL `http://localhost:8000/`
- Swagger UI `http://localhost:8000/docs`

## Tests

The tests directory can be found in `./tests`

- To run all tests use `python3 -m pytest`
- To run a specific test use `python3 -m pytest tests/test_main.py::test_name` e.g. `python3 -m pytest tests/test_main.py::test_index_returns_hello_world_message`
