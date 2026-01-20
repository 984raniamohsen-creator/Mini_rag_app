from fastapi import FastAPI ,APIRouter
import os
base_router = APIRouter(
    prefix="/api/v1"
    ,tags=["/api/v1"])
@base_router.get("/")
async def welcome_message():
    app_name=os.getenv("APP_NAME","Mini RAG App")
    app_version=os.getenv("version_number","0.1")
    return {"message": f"Welcome to the {app_name} v{app_version}u!"}