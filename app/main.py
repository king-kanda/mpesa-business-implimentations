from fastapi import FastAPI
from app.routes.api import api_router
import uvicorn

app = FastAPI()

app.include_router(api_router)


@app.get("/")
async def read_root():
    return {"Hello": "World"}


if __name__ == "__main__":
    uvicorn.run("main:app",
                host="0.0.0.0",
                port=8000,
                log_level="info",
                reload=True)
