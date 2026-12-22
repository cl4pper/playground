class FindingException(Exception):
	def __init__(self, message):
		self.message = message
		super().__init__(self.message)

	def __str__(self):
		return f"Error code: 409 - {self.message}"
