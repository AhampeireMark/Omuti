
from fastapi import FastAPI
from app.routes import router

app = FastAPI(title="Carbon Platform API")

app.include_router(router)
