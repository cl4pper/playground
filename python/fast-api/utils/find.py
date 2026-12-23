def find(list, prop: str, value):
	"""Search into a <list> for an element with property <prop> equals to <value>."""
	return next((i for i in list if getattr(i, prop) == value), None)
