# URL Shortener

A web service that turns long URLs into short links and tracks how many times each one is clicked.

## What v1 does
- Create a short link from a long URL
- Redirect the short link to the original URL
- Count clicks on each link

## What v1 does NOT do (yet)
- User accounts / login
- Dashboard
- Custom domains
- Link expiry

## Planned endpoints
- `POST /links` takes a long URL and returns a short code
- `GET /{code}` redirects to the original URL
- `GET /links/{code}/stats` returns the click count

## Tech stack (planned)
Python, FastAPI, PostgreSQL, Redis, Docker