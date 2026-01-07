from fastapi import FastAPI

from app.api.routes import router as api_router
from app.db.init_db import init_db

app = FastAPI(title="My Social Network")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(api_router)


@app.get("/")
def root():
    return {"status": "ok", "message": "Server is running"}
