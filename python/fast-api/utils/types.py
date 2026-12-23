from pydantic import BaseModel


class ItemDTO(BaseModel):
	id: int
	name: str
	stock: int

class PostItemDTO(BaseModel):
	name: str
	stock: int = 0 # not mandatory
