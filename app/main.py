import json
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader, select_autoescape
from pydantic import BaseModel

APP_DIR = Path(__file__).resolve().parent
ROOT_DIR = APP_DIR.parent
DATA_PATH = APP_DIR / "data.json"
MESSAGES_PATH = ROOT_DIR / "messages.txt"

app = FastAPI(title="Aditya Kumbar Portfolio")
app.mount("/static", StaticFiles(directory=ROOT_DIR / "static"), name="static")
environment = Environment(
    loader=FileSystemLoader(ROOT_DIR / "templates"),
    autoescape=select_autoescape(["html", "xml"]),
)


class ContactMessage(BaseModel):
    name: str
    email: str
    message: str


def load_data() -> dict:
    with DATA_PATH.open("r", encoding="utf-8") as data_file:
        return json.load(data_file)


@app.get("/", response_class=HTMLResponse)
async def portfolio(request: Request) -> HTMLResponse:
    template = environment.get_template("index.html")
    return HTMLResponse(template.render(request=request, data=load_data()))


@app.get("/api/projects")
async def projects() -> list[dict]:
    return load_data()["projects"]


@app.get("/api/skills")
async def skills() -> dict[str, list[str]]:
    return load_data()["skills"]


@app.post("/api/contact")
async def contact(message: ContactMessage) -> dict[str, str]:
    with MESSAGES_PATH.open("a", encoding="utf-8") as messages_file:
        messages_file.write(
            f"Name: {message.name}\nEmail: {message.email}\nMessage: {message.message}\n---\n"
        )
    return {"message": "Message received. Thanks for reaching out!"}
