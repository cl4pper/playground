from fastapi import FastAPI, HTTPException

from utils.custom_exceptions import FindingException, NotFoundException
from utils.find import find
from utils.types import ItemDTO, PostItemDTO

app = FastAPI()

items: list[ItemDTO] = [ItemDTO(id=1, name='card', stock=0)]

@app.get("/items")
def get_items():
	return items

@app.get("/items/{id}")
def get_item(id: int):
	try:
		item = find(items, "id", id)
		if item is None:
			raise NotFoundException("Item not found!")

		return item
	except NotFoundException as err:
		raise HTTPException(status_code=404, detail=err.message) from err

# TODO: move this away
def create_item(item: PostItemDTO):
	"""
	Check if item does not already exists then
	create an ItemT with id based on list length.
	"""

	if find(items, "name", item.name) is not None:
		raise FindingException("Value already registered!")

	id: int = len(items) + 1
	new_item: ItemDTO = ItemDTO(id=id, name=item.name, stock=item.stock)
	items.append(new_item)

@app.post("/items")
def post_item(item: PostItemDTO):
	try:
		create_item(item)
	except FindingException as err:
		raise HTTPException(status_code=409, detail=err.message) from err
	return items
