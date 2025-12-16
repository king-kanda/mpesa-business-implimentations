from fastapi import FastAPI, APIRouter

payments_router = APIRouter(
    prefix="/payments",
    tags=["payments"],
    responses={404: {
        "description": "Not found"
    }},
)


@payments_router.get("/")
async def get_payments():
    return {"message": "List of payments"}


@payments_router.post("/")
async def create_payment():
    return {"message": "Payment created"}
