import requests
from fastapi import APIRouter, HTTPException

from utils.custom_response import custom_response

router = APIRouter()
route: str = "/v1/posts"
route_placeholder: str = "https://jsonplaceholder.typicode.com/posts"

@router.get(route)
def get_posts():
	try:
		response = requests.get(route_placeholder, timeout=10)
		response.raise_for_status()

		data = response.json()

		return custom_response(data)
	except requests.RequestException as err:
		raise HTTPException(status_code=502, detail="Could not fetch posts") from err
