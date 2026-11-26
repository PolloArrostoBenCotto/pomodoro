import os
from pathlib import Path

from fastapi import FastAPI, Request #type: ignore
from fastapi.responses import FileResponse, HTMLResponse #type: ignore
from fastapi.staticfiles import StaticFiles #type: ignore
from fastapi.templating import Jinja2Templates #type: ignore


BASE_DIR = Path(__file__).parent
app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request},)

@app.get("/Pomo", response_class=HTMLResponse)
async def Pomo(request: Request):
    return templates.TemplateResponse("Pomo.html",{"request": request},)

@app.get("/Chrono", response_class=HTMLResponse)
async def Chrono(request: Request):
    return templates.TemplateResponse("Chrono.html",{"request": request},)