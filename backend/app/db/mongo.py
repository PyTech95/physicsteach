"""MongoDB connection and collection names."""
from pymongo import ASCENDING, DESCENDING, MongoClient

from app.core.config import get_settings

_client = None


def get_client():
    global _client
    if _client is None:
        uri = get_settings().mongodb_uri
        if uri.startswith("mongomock://"):            # in-memory stand-in, used by the tests only
            import mongomock
            _client = mongomock.MongoClient()
        else:
            _client = MongoClient(uri, serverSelectionTimeoutMS=5000, tz_aware=False)
    return _client


def get_db():
    return get_client()[get_settings().mongodb_db]


def reset_client():
    """Forget the connection (tests use this to start from an empty database)."""
    global _client
    _client = None


def ensure_indexes():
    db = get_db()
    db.admins.create_index([("username_lower", ASCENDING)], unique=True)
    db.sessions.create_index([("expires_at", ASCENDING)], expireAfterSeconds=0)
    db.leads.create_index([("created_at", DESCENDING)])
    db.leads.create_index([("status", ASCENDING)])
    db.leads.create_index([("phone", ASCENDING)])
    db.cities.create_index([("slug", ASCENDING)], unique=True)
    db.courses.create_index([("key", ASCENDING)], unique=True)
    db.chapters.create_index([("cls", ASCENDING), ("n", ASCENDING)])
    db.posts.create_index([("slug", ASCENDING)], unique=True)
    db.posts.create_index([("date", DESCENDING)])
