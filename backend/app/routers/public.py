"""Open to everyone: health check, the data the frontend is built from, and the demo form."""
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from app.core.security import client_hash
from app.db.mongo import get_db
from app.models.schemas import LeadIn
from app.services import leads, site_data

router = APIRouter(prefix="/api", tags=["public"])


@router.get("/health")
def health():
    get_db().command("ping")
    return {"status": "ok"}


@router.get("/public/site-data")
def get_site_data():
    return site_data.build()


@router.post("/leads")
def create_lead(data: LeadIn, request: Request):
    _saved, code = leads.create(data, client_hash(request))
    return JSONResponse({"ok": True}, status_code=code)
