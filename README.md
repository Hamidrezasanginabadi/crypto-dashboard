
# Crypto Price Dashboard (FastAPI)

This project is a full-stack coding sample that:
- Fetches crypto prices (BTC/USDT, ETH/USDT, SOL/USDT) from a public exchange API
- Stores prices in a local SQLite database
- Exposes a REST API using FastAPI
- Renders a dashboard with interactive charts using Chart.js
- Uses a background worker to keep data updated

## Tech stack
- Python 3.x
- FastAPI
- Uvicorn
- SQLite
- HTTPX
- Jinja2 templates
- Chart.js (via CDN)

## How to run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Then open: http://127.0.0.1:8000

API docs: http://127.0.0.1:8000/docs
