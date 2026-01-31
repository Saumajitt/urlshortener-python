from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel, HttpUrl
from app.db.database import SessionLocal
from app.services.shortener import create_short_url, get_original_url, get_url_stats
from app.core.config import settings

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class URLCreate(BaseModel):
    url: HttpUrl

class URLResponse(BaseModel):
    short_url: str
    original_url: str
    short_code: str

class URLStats(BaseModel):
    short_code: str
    original_url: str
    clicks: int

@router.post("/shorten", response_model=URLResponse)
def shorten_url(data: URLCreate, db: Session = Depends(get_db)):
    url = create_short_url(db, str(data.url))
    return URLResponse(
        short_url=f"{settings.base_url}/{url.short_code}",
        original_url=url.original_url,
        short_code=url.short_code
    )

@router.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    original_url = get_original_url(db, short_code)
    if not original_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=original_url, status_code=307)

@router.get("/{short_code}/stats", response_model=URLStats)
def url_stats(short_code: str, db: Session = Depends(get_db)):
    url = get_url_stats(db, short_code)
    if not url:
        raise HTTPException(status_code=404, detail="URL not found")
    return URLStats(short_code=url.short_code, original_url=url.original_url, clicks=url.clicks)

@router.get("/health/check")
def health():
    return {"status": "UP"}