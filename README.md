# URL Shortener — Python/FastAPI

A high-performance URL shortening service built with **FastAPI**, **PostgreSQL**, and **Redis** caching.

## Features

- **Base62 Encoding** — Short, unique codes
- **Redis Caching** — Sub-millisecond redirect latency
- **PostgreSQL** — Persistent storage
- **Click Analytics** — Track URL visits
- **Swagger UI** — Interactive API docs at `/docs`

## Tech Stack

| Component | Technology |
|-----------|------------|
| Framework | FastAPI |
| Language | Python 3.12 |
| Database | PostgreSQL |
| Cache | Redis |
| Container | Docker |

## Quick Start

### 1. Start Infrastructure
```bash
cd docker && docker-compose up -d
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Application
```bash
uvicorn app.main:app --reload
```

### 4. Test Endpoints
```bash
# Shorten URL
curl -X POST http://localhost:8000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://google.com"}'

# Redirect (browser)
http://localhost:8000/{short_code}

# Stats
curl http://localhost:8000/{short_code}/stats
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/shorten` | Create short URL |
| GET | `/{code}` | Redirect to original |
| GET | `/{code}/stats` | Get click stats |
| GET | `/health/check` | Health check |
| GET | `/docs` | Swagger UI |

## Project Structure

```
urlshortener-python/
├── app/
│   ├── api/
│   │   └── routes.py       # API endpoints
│   ├── core/
│   │   └── config.py       # Settings
│   ├── db/
│   │   └── database.py     # DB connection
│   ├── models/
│   │   └── url.py          # SQLAlchemy model
│   ├── services/
│   │   └── shortener.py    # Business logic
│   └── main.py             # FastAPI app
├── docker/
│   └── docker-compose.yml
├── scripts/
│   └── load_test.py
└── requirements.txt
```

## License

MIT
