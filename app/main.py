from fastapi import FastAPI
from app.api.routes import router
from app.db.database import engine
from app.models.url import Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="URL Shortener", version="1.0.0")

app.include_router(router)

@app.get("/")
def root():
    return {"message": "URL Shortener API", "docs": "/docs"}