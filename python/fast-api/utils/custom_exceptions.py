class FindingException(Exception):
	def __init__(self, message):
		self.message = f"Status code: 409 - {message}"
		super().__init__(self.message)

class NotFoundException(Exception):
	def __init__(self, message):
		self.message = f"Status code: 404 - {message}"
		super().__init__(self.message)
