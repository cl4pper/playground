# FastAPI

A minimal [FastAPI](https://fastapi.tiangolo.com/) app for practicing how to build APIs in Python.

## Setup

FastAPI and Uvicorn are already listed in the root `requirements.txt`. From the `python/` folder:

- ```source playground_env/bin/activate``` to start the environment
- ```pip install -r requirements.txt``` if the dependencies aren't installed yet

## Running the server

From inside this folder:

- ```uvicorn main:app --reload```

`main:app` means "the `app` object in `main.py`". `--reload` restarts the server whenever you save a change.

The server runs at http://127.0.0.1:8000.

## Endpoints

| Method | Path | Response |
|---|---|---|
| GET | `/` | `{"Hello": "World"}` |

## Interactive docs

FastAPI generates API docs automatically while the server runs:

- http://127.0.0.1:8000/docs (Swagger UI, where you can try out requests)
- http://127.0.0.1:8000/redoc (ReDoc)
