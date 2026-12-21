from typing import TypedDict

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
	return {"Hello": "World"}


class ItemT(TypedDict):
	id: int
	name: str

items: list[ItemT] = [{ 'id': 1, 'name': 'card' }]

'''
@app.get("/items")
def get_items():
	return items
'''

def add_item(item: str):
	try:
		# check if item is not already registered
		res = next((i for i in items if i['name'] == item), None)
		if res != None:
			raise ValueError("Error")

		# get the items list actual length then create an id
		id: int = len(items) + 1
		new_item: ItemT = { 'id': id, 'name': item }
		items.append(new_item)
	except ValueError:
		print("Value already registered!")
		return

@app.post("/items")
def create_item(item: str):
	add_item(item)
