import secrets

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl

app = FastAPI()

# In-memory storage: short code -> {"url": ..., "clicks": ...}
links = {}


class LinkCreate(BaseModel):
    url: HttpUrl


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/links")
def create_link(payload: LinkCreate):
    code = secrets.token_urlsafe(4)
    links[code] = {"url": str(payload.url), "clicks": 0}
    return {"code": code, "url": str(payload.url)}


@app.get("/links/{code}/stats")
def link_stats(code: str):
    link = links.get(code)
    if link is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    return {"code": code, "url": link["url"], "clicks": link["clicks"]}


@app.get("/{code}")
def redirect_to_url(code: str):
    link = links.get(code)
    if link is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    link["clicks"] += 1
    return RedirectResponse(url=link["url"], status_code=307)