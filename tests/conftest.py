import os

os.environ["SECRET_KEY"] = "test-secret-key-test-secret-key-1234"
os.environ["DATABASE_URL"] = "sqlite+aiosqlite://"

import httpx
import pytest
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.models import application, candidate, company, job, user  # noqa: F401  (register tables)


@pytest.fixture
async def client():
    engine = create_async_engine(
        "sqlite+aiosqlite://",
        poolclass=StaticPool,
        connect_args={"check_same_thread": False},
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    sessions = async_sessionmaker(engine, expire_on_commit=False)

    async def override_get_db():
        async with sessions() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()
    await engine.dispose()


async def signup(client, email, role, password="password123"):
    r = await client.post(
        "/api/v1/accounts/create", json={"email": email, "password": password, "role": role}
    )
    assert r.status_code == 201, r.text
    r = await client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}


COMPANY = {"name": "LazareX", "industry": "Technology", "province": "Harare"}
CANDIDATE = {
    "full_name": "Chaminuka Mupunga",
    "phone": "+263771234567",
    "city": "Harare",
    "province": "Harare",
    "skills": "Python, FastAPI",
}
JOB = {
    "title": "Backend Engineer",
    "description": "Build APIs",
    "industry": "Technology",
    "city": "Harare",
    "province": "Harare",
    "job_type": "Full-time",
    "salary_min": 500,
    "salary_max": 1000,
}


@pytest.fixture
async def company_headers(client):
    h = await signup(client, "hr@lazarex.africa", "company")
    r = await client.post("/api/v1/companies/me", json=COMPANY, headers=h)
    assert r.status_code == 201, r.text
    return h


@pytest.fixture
async def candidate_headers(client):
    h = await signup(client, "chami@example.com", "candidate")
    r = await client.post("/api/v1/candidates/me", json=CANDIDATE, headers=h)
    assert r.status_code == 201, r.text
    return h
