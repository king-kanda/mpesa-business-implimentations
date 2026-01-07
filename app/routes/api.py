from app.controllers.paymentsController import payments_router
from fastapi import FastAPI, APIRouter


api_router = APIRouter()
api_router.include_router(payments_router)




