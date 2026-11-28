"""Tests run against an in-memory stand-in for MongoDB (mongomock), so they need no database server."""
import os

os.environ["MONGODB_URI"] = "mongomock://tests"
os.environ["MONGODB_DB"] = "physicsteach_test"
os.environ["SETUP_CODE"] = "test-setup-code"
os.environ["COOKIE_SECURE"] = "false"
os.environ["PUBLISH_COMMAND"] = "python3 -c \"print('PUBLISHED 3470 pages')\""

import pytest
from fastapi.testclient import TestClient

from app.core import security
from app.db import mongo

X = {"X-Requested-With": "XMLHttpRequest"}


@pytest.fixture()
def client():
    mongo.reset_client()
    security._failures.clear()
    from app.main import app
    with TestClient(app) as c:
        yield c


@pytest.fixture()
def admin(client):
    r = client.post("/api/admin/setup", json={"code": "test-setup-code", "username": "owner", "password": "a-long-password"}, headers=X)
    assert r.status_code == 200, r.text
    return client
