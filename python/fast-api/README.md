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
| GET | `/items` | The full items list, e.g. `[{"id": 1, "name": "card", "stock": 0}]` |
| GET | `/items/{id}` | One item, e.g. `{"id": 1, "name": "card", "stock": 0}` |
| POST | `/items` | The full items list, including the new item |

- `GET /items/{id}` returns `404 Not Found` with `{"detail": "Status code: 404 - Item not found!"}` if no item has that `id`, and `422` if `id` isn't a number.
- `POST /items` takes a JSON body: `{"name": "dice", "stock": 3}`. `name` is required, and `stock` is optional (defaults to `0`). It adds the item with an auto-incremented `id`. If the name is already registered, it returns `409 Conflict` with `{"detail": "Status code: 409 - Value already registered!"}`. A missing `name` or a wrong type returns `422`.

The list starts with one item (`card`) and is kept in memory only, so it resets when the server restarts.

## Trying it with curl

```
curl 'http://127.0.0.1:8000/items'
curl 'http://127.0.0.1:8000/items/1'
curl -X POST -H 'Content-Type: application/json' -d '{"name": "dice", "stock": 3}' 'http://127.0.0.1:8000/items'
```

`POST /items` reads a JSON body, so it needs the `Content-Type: application/json` header and the body in `-d`. Wrap URLs and the JSON in single quotes so zsh doesn't treat `?`, `&`, `{` or `"` as special characters.

## Project structure

```
fast-api/
├── main.py                  # the app and its routes
└── utils/
    ├── custom_exceptions.py # FindingException (409) and NotFoundException (404)
    ├── find.py              # find(list, prop, value): first element whose <prop> equals <value>, or None
    └── types.py             # Pydantic models: ItemDTO (a stored item) and PostItemDTO (the POST body)
```

`main.py` uses `find` to look items up and raises a custom exception when a lookup fails. Each route catches that exception and raises an `HTTPException` with the matching status code, which FastAPI sends to the client as the error response.

## Interactive docs

FastAPI generates API docs automatically while the server runs:

- http://127.0.0.1:8000/docs (Swagger UI, where you can try out requests)
- http://127.0.0.1:8000/redoc (ReDoc)
