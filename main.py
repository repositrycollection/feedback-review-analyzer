from fastapi import FastAPI
from api.routes import router
from core.logger import setup_logging

app = FastAPI(title="Feedback Review Analyzer", version="2.0")

setup_logging()
app.include_router(router)
