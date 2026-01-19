from fastapi import FastAPI ,APIRouter

base_router = APIRouter(
    prefix="/api/v1"
    ,tags=["/api/v1"])
@base_router.get("/")
def welcome_message():
    return {"message": "Welcome to the Mini RAG App!"}