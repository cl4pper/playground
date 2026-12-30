from fastapi import FastAPI
from fastapi import status as FastAPIStatus

from api.v1.posts import router as posts_router

app = FastAPI()
app.include_router(posts_router)

@app.get("/")
def health_check():
	return {"status": FastAPIStatus.HTTP_200_OK}
