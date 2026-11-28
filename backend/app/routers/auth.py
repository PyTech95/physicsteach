"""Creating the admin account, signing in and out, changing the password."""
from fastapi import APIRouter, Depends, Request, Response

from app.core import security
from app.models.schemas import LoginIn, PasswordIn, SetupIn
from app.services import auth

router = APIRouter(prefix="/api/admin", tags=["admin: account"])


@router.get("/session")
def session(request: Request):
    """What the admin pages ask first: is there an admin yet, and is this browser signed in?"""
    admin = security.current_admin(request)
    return {"admin_exists": auth.admin_exists(), "signed_in": bool(admin), "username": admin["username"] if admin else None}


@router.post("/setup", dependencies=[Depends(security.from_this_site)])
def setup(data: SetupIn, request: Request, response: Response):
    auth.setup(data, request, response)
    return {"ok": True}


@router.post("/login", dependencies=[Depends(security.from_this_site)])
def login(data: LoginIn, request: Request, response: Response):
    admin = auth.login(data, request, response)
    return {"ok": True, "username": admin["username"]}


@router.post("/logout", dependencies=[Depends(security.from_this_site)])
def logout(request: Request, response: Response):
    security.end_session(request, response)
    return {"ok": True}


@router.post("/password")
def password(data: PasswordIn, request: Request, admin=Depends(security.require_admin)):
    auth.change_password(admin, data, request)
    return {"ok": True}
