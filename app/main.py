
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

import asyncio

from . import scheduler
from .api import router as api_router

app = FastAPI(title="Crypto Price Dashboard")
app.include_router(api_router)

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.on_event("startup")
async def startup_event():
    asyncio.create_task(scheduler.price_worker())


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    return templates.TemplateResponse("prices.html", {"request": request})


@app.get("/forecast", response_class=HTMLResponse)
async def forecast(request: Request):
    return templates.TemplateResponse("forecast.html", {"request": request})
