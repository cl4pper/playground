from fastapi import status as FastAPIStatus


def custom_response(data):
	status: int = FastAPIStatus.HTTP_200_OK
	if not any(data):
		status = FastAPIStatus.HTTP_204_NO_CONTENT

	return { "status": status, "data": data }
