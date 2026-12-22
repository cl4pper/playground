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
| GET | `/items` | The full items list, e.g. `[{"id": 1, "name": "card"}]` |
| GET | `/items/{id}` | One item, e.g. `{"id": 1, "name": "card"}` |
| POST | `/items?item=<name>` | The full items list, including the new item |

- `GET /items/{id}` returns `404 Not Found` with `{"detail": "Status code: 404 - Item not found!"}` if no item has that `id`, and `422` if `id` isn't a number.
- `POST /items` adds an item with an auto-incremented `id`. If the name is already registered, it returns `409 Conflict` with `{"detail": "Status code: 409 - Value already registered!"}`.

The list starts with one item (`card`) and is kept in memory only, so it resets when the server restarts.

## Trying it with curl

```
curl 'http://127.0.0.1:8000/items'
curl 'http://127.0.0.1:8000/items/1'
curl -X POST 'http://127.0.0.1:8000/items?item=dice'
```

`item` is a query parameter, so no JSON body or `Content-Type` header is needed. Wrap URLs in single quotes so zsh doesn't treat `?` and `&` as special characters.

## Project structure

```
fast-api/
├── main.py                  # the app and its routes
└── utils/
    ├── custom_exceptions.py # FindingException (409) and NotFoundException (404)
    └── find.py              # find(list, prop, value): first element whose <prop> equals <value>, or None
```

`main.py` uses `find` to look items up and raises a custom exception when a lookup fails. Each route catches that exception and raises an `HTTPException` with the matching status code, which FastAPI sends to the client as the error response.

## Interactive docs

FastAPI generates API docs automatically while the server runs:

- http://127.0.0.1:8000/docs (Swagger UI, where you can try out requests)
- http://127.0.0.1:8000/redoc (ReDoc)
