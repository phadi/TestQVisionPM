#http://127.0.0.1:8000

from fastapi import FastAPI
from Api.EventRoutes import router as event_router

app = FastAPI(title="Test QVision PM")

app.include_router(event_router, prefix="/eventos")






