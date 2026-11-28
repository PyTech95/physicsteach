"""The Publish button: rebuild the React site with what is saved in MongoDB.

The work is done by a shell script (deploy/publish.sh by default). It builds the
site into a new folder and switches the live site over only if the build passes,
so a failed build never changes what visitors see.
"""
import shlex
import subprocess
import threading

from app.core.config import REPO_DIR, get_settings
from app.core.security import now
from app.db.mongo import get_db

_lock = threading.Lock()


def _command():
    cmd = get_settings().publish_command.strip()
    if cmd.lower() == "off":
        return None
    return shlex.split(cmd) if cmd else ["bash", str(REPO_DIR / "deploy" / "publish.sh")]


def status():
    doc = get_db().settings.find_one({"_id": "publish"}) or {}
    iso = lambda d: d.isoformat() + "Z" if d else None
    seconds = 0
    if doc.get("started_at"):
        seconds = int(((doc.get("finished_at") if doc.get("status") != "building" else None) or now()).timestamp()
                      - doc["started_at"].timestamp())
    return dict(status=doc.get("status", "idle"), message=doc.get("message", ""), dirty=bool(doc.get("dirty")),
                enabled=_command() is not None, started_at=iso(doc.get("started_at")), finished_at=iso(doc.get("finished_at")),
                published_at=iso(doc.get("published_at")), pages=doc.get("pages"), seconds=max(0, seconds))


def _set(**fields):
    get_db().settings.update_one({"_id": "publish"}, {"$set": fields}, upsert=True)


def start():
    """Returns False if a publish is already running or the button is switched off."""
    cmd = _command()
    if cmd is None:
        return False
    with _lock:
        if (get_db().settings.find_one({"_id": "publish"}) or {}).get("status") == "building":
            return False
        _set(status="building", message="", started_at=now(), finished_at=None)
    threading.Thread(target=_run, args=(cmd,), name="publish", daemon=True).start()
    return True


def _run(cmd):
    try:
        run = subprocess.run(cmd, cwd=str(REPO_DIR), capture_output=True, text=True, timeout=3600)
        lines = [line for line in (run.stdout + "\n" + run.stderr).splitlines() if line.strip()]
        if run.returncode != 0:
            _set(status="error", finished_at=now(), message="\n".join(lines[-12:])[-1500:] or "The build stopped without a message.")
            return
        pages = None
        for line in reversed(lines):
            if line.startswith("PUBLISHED"):
                digits = "".join(ch for ch in line if ch.isdigit())
                pages = int(digits) if digits else None
                break
        _set(status="ok", finished_at=now(), published_at=now(), dirty=False, pages=pages,
             message="%s pages are live." % pages if pages else "The website has been rebuilt.")
    except Exception as exc:                              # the live site stays as it was
        _set(status="error", finished_at=now(), message=str(exc)[:800])


def recover():
    """If the server stopped in the middle of a publish, do not leave the status stuck on 'building'."""
    db = get_db()
    if (db.settings.find_one({"_id": "publish"}) or {}).get("status") == "building":
        _set(status="error", finished_at=now(), message="The server restarted during the last publish. Press Publish again.")
