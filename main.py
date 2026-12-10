import secrets

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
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

@app.get("/{code}")
def redirect_to_url(code: str):
    url = links.get(code)
    if url is None:
        raise HTTPException(status_code=404, detail="Short link not found")
    return RedirectResponse(url=url, status_code=307)