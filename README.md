# FastAPI Todo

This is a quick course in FastAPI which should implement:

- Basic API endpoints to CRUD over a TODO list
- SQL Alchemy for Sql Database ORM
- Tests using pytest

## How to run it

Install the Python version from `.python-version` and Pipenv using `python3 -m pip install --user pipenv`

Install python dependencies, including the dev tools, into the project virtual environment using `pipenv install --dev`

Activate the virtual environment using `pipenv shell`

Use `fastapi dev main.py` that will start the server and swagger docs. For port forwarding use the flag `--port` and specify the port

- Server URL `http://localhost:8000/`
- Swagger UI `http://localhost:8000/docs`

## Tests

The tests directory can be found in `./tests`

- Run all tests `python3 -m pytest`
- Run all tests with coverage report `python3 -m pytest --cov=. --cov-report=html` for a visual representation of the tests coverage, open `htmlcov/index.html` in a browser
- Run a specific test `python3 -m pytest tests/test_main.py::test_name` e.g. `python3 -m pytest tests/test_main.py::test_index_returns_hello_world_message`
