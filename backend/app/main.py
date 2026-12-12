"""PhysicsTeach API.

Run on your own computer:   uvicorn app.main:app --reload --port 8000        (from the backend folder)
Run on a server:            uvicorn app.main:app --host 127.0.0.1 --port 8000 --proxy-headers
API documentation:          http://localhost:8000/api/docs
"""
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse

from app.core import security
from app.core.config import get_settings
from app.db.mongo import ensure_indexes
from app.routers import admin, auth, public
from app.services import auth as auth_service
from app.services import publish, seed


@asynccontextmanager
async def lifespan(app: FastAPI):
    ensure_indexes()
    counts = seed.seed_if_empty()
    if counts:
        print("First start: loaded the website content into MongoDB:", counts, flush=True)
    if seed.refresh_text_defaults():
        print("Updated the home page title and description to the shorter default wording.", flush=True)
        from app.services.common import mark_dirty
        mark_dirty()
    added = seed.seed_posts_once()
    if added:
        print("Added %d starter blog posts. Press Publish in the admin panel to put them on the website." % added, flush=True)
        from app.services.common import mark_dirty
        mark_dirty()
    publish.recover()
    if not auth_service.admin_exists():
        print("No admin yet. Create one at  /admin/setup/?code=%s   (or run: python -m scripts.create_admin)"
              % security.setup_code(), flush=True)
    yield


app = FastAPI(title="PhysicsTeach API", version="1.0.0", lifespan=lifespan,
              docs_url="/api/docs", openapi_url="/api/openapi.json", redoc_url=None)

settings = get_settings()
if settings.origins:
    app.add_middleware(CORSMiddleware, allow_origins=settings.origins, allow_credentials=True,
                       allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"], allow_headers=["Content-Type", "X-Requested-With"])

app.include_router(public.router)
app.include_router(auth.router)
app.include_router(admin.router)


@app.middleware("http")
async def api_headers(request: Request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/api"):
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Robots-Tag"] = "noindex, nofollow"
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    return response


@app.exception_handler(HTTPException)
async def http_error(request: Request, exc: HTTPException):
    """Every error has the same shape: {"errors": ["message", ...]}."""
    detail = exc.detail
    errors = detail["errors"] if isinstance(detail, dict) and "errors" in detail else [str(detail)]
    return JSONResponse({"errors": errors}, status_code=exc.status_code)


# ------------------------------------------------------------------ optional: serve the built website too
# nginx normally serves the website files (see deploy/nginx.conf). Set SERVE_FRONTEND_DIR to let this app do it,
# which is handy for a quick look on a server that has no nginx yet.
if settings.serve_frontend_dir:
    @app.api_route("/{path:path}", methods=["GET", "HEAD"], include_in_schema=False)
    def website(path: str):
        site_dir = os.path.realpath(settings.serve_frontend_dir)      # looked up each time: Publish moves this link
        full = os.path.realpath(os.path.join(site_dir, path))
        if not (full == site_dir or full.startswith(site_dir + os.sep)) or any(p.startswith(".") for p in path.split("/")):
            raise HTTPException(status_code=404, detail="Not found")
        if os.path.isdir(full):
            if path and not path.endswith("/"):
                return RedirectResponse("/" + path + "/", status_code=301)
            full = os.path.join(full, "index.html")
        if not os.path.isfile(full):
            missing = os.path.join(site_dir, "404.html")
            if os.path.isfile(missing):
                return FileResponse(missing, status_code=404)
            raise HTTPException(status_code=404, detail="Not found")
        return FileResponse(full)
