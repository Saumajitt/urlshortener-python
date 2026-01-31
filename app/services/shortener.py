import string
import random
import redis
from sqlalchemy.orm import Session
from app.models.url import URL
from app.core.config import settings

# Redis connection
redis_client = redis.from_url(settings.redis_url)

# Base62 characters
CHARS = string.ascii_letters + string.digits

def generate_short_code(length: int = 6) -> str:
    return ''.join(random.choices(CHARS, k=length))

def create_short_url(db: Session, original_url: str) -> URL:
    # Generate unique short code
    while True:
        short_code = generate_short_code()
        existing = db.query(URL).filter(URL.short_code == short_code).first()
        if not existing:
            break
    
    # Save to DB
    url = URL(short_code=short_code, original_url=original_url)
    db.add(url)
    db.commit()
    db.refresh(url)
    
    # Cache in Redis
    redis_client.setex(f"url:{short_code}", 3600, original_url)
    
    return url

def get_original_url(db: Session, short_code: str) -> str | None:
    # Try cache first
    cached = redis_client.get(f"url:{short_code}")
    if cached:
        # Increment clicks async
        db.query(URL).filter(URL.short_code == short_code).update({"clicks": URL.clicks + 1})
        db.commit()
        return cached.decode()
    
    # Cache miss - query DB
    url = db.query(URL).filter(URL.short_code == short_code).first()
    if url:
        # Cache for next time
        redis_client.setex(f"url:{short_code}", 3600, url.original_url)
        url.clicks += 1
        db.commit()
        return url.original_url
    
    return None

def get_url_stats(db: Session, short_code: str) -> URL | None:
    return db.query(URL).filter(URL.short_code == short_code).first()