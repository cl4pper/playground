from typing import TypedDict

from fastapi import FastAPI, HTTPException
from utils.custom_exceptions import FindingException, NotFoundException
from utils.find import find

app = FastAPI()

class ItemT(TypedDict):
	id: int
	name: str

items: list[ItemT] = [{ 'id': 1, 'name': 'card' }]

@app.get("/items")
def get_items():
	return items

@app.get("/items/{id}")
def get_item(id: int):
	try:
		item = find(items, "id", id)
		if item == None:
			raise NotFoundException("Item not found!")

		return item
	except NotFoundException as err:
		raise HTTPException(status_code=404, detail=err.message)

def add_item(item: str):
	# check if item is not already registered
	if find(items, "name", item) != None:
		raise FindingException("Value already registered!")

	# get the items list actual length then create an id
	id: int = len(items) + 1
	new_item: ItemT = { 'id': id, 'name': item }
	items.append(new_item)

@app.post("/items")
def create_item(item: str):
	try:
		add_item(item)
	except FindingException as err:
		raise HTTPException(status_code=409, detail=err.message)
	return items
