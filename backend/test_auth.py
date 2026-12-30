import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import auth
import models
from database import Base, get_db
from routes.auth import router
from ai.seed_data import seed_database


@pytest.fixture
def client():
    engine = create_engine("sqlite://", poolclass=StaticPool, connect_args={"check_same_thread":False})
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)
    def db():
        with session() as s:
            yield s
    app = FastAPI()
    app.include_router(router)
    app.dependency_overrides[get_db] = db
    with TestClient(app) as c:
        yield c, session
    engine.dispose()


def test_signup_and_login(client):
    c, session = client
    user = dict(email="student@example.org", password="fictional-test-password")
    assert c.post("/api/auth/login", json=user).status_code == 401
    with session() as db:
        assert db.query(models.User).count() == 0
    assert c.post("/api/auth/register", json=dict(user, role="admin")).status_code == 422
    assert c.post("/api/auth/register", json=user).status_code == 200
    assert c.post("/api/auth/login", json=dict(user, password="wrong")).status_code == 401
    token = c.post("/api/auth/login", json=user).json()["access_token"]
    assert c.get("/api/auth/me", headers={"Authorization":"Bearer "+token}).json()["role"] == "student"
    with session() as db:
        db.query(models.User).update({"is_active":False})
        db.commit()
    assert c.post("/api/auth/login", json=user).status_code == 401


def test_seed_and_legacy_account(client, monkeypatch):
    c, session = client
    with session() as db:
        seed_database(db)
        assert db.query(models.User).count() == 0
        db.add(models.User(email="admin@internhub.com", role="admin", hashed_password=auth.hash_password("sample-password")))
        db.commit()
    assert c.post("/api/auth/login", json={"email":"admin@internhub.com","password":"sample-password"}).status_code == 401
    monkeypatch.setattr("routes.auth.GOOGLE_CLIENT_ID", "test-client")
    monkeypatch.setattr("routes.auth.GOOGLE_CLIENT_SECRET", "test-only")
    assert c.get("/api/auth/google/callback?code=fixture&state=missing").status_code == 400
