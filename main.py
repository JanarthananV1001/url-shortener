import secrets

from fastapi import FastAPI
from pydantic import BaseModel, HttpUrl

app = FastAPI()

# In-memory storage: short code -> original URL
links = {}


class LinkCreate(BaseModel):
    url: HttpUrl


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/links")
def create_link(payload: LinkCreate):
    code = secrets.token_urlsafe(4)
    links[code] = str(payload.url)
    return {"code": code, "url": str(payload.url)}