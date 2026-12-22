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
| POST | `/items?item=<name>` | The full items list, e.g. `[{"id": 1, "name": "dice"}]` |

`POST /items` adds an item with an auto-incremented `id`. If the name is already registered, it returns `409 Conflict` with `{"detail": "Value already registered!"}`. Items are kept in memory only, so they're cleared when the server restarts.

## Trying it with curl

```
curl 'http://127.0.0.1:8000/'
curl -X POST 'http://127.0.0.1:8000/items?item=dice'
```

`item` is a query parameter, so no JSON body or `Content-Type` header is needed. Wrap URLs in single quotes so zsh doesn't treat `?` and `&` as special characters.

## Interactive docs

FastAPI generates API docs automatically while the server runs:

- http://127.0.0.1:8000/docs (Swagger UI, where you can try out requests)
- http://127.0.0.1:8000/redoc (ReDoc)
