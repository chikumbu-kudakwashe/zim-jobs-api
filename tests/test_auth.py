from tests.conftest import signup


async def test_register_login_and_me(client):
    h = await signup(client, "A@Example.com", "candidate")
    r = await client.get("/api/v1/accounts/me", headers=h)
    assert r.status_code == 200
    assert r.json()["email"] == "a@example.com"
    assert "hashed_password" not in r.json()


async def test_duplicate_email_rejected(client):
    await signup(client, "a@example.com", "candidate")
    r = await client.post(
        "/api/v1/accounts/create", json={"email": "a@example.com", "password": "password123"}
    )
    assert r.status_code == 400


async def test_cannot_self_register_as_admin(client):
    r = await client.post(
        "/api/v1/accounts/create",
        json={"email": "x@example.com", "password": "password123", "role": "admin"},
    )
    assert r.status_code == 422


async def test_weak_password_rejected(client):
    r = await client.post(
        "/api/v1/accounts/create", json={"email": "x@example.com", "password": "short"}
    )
    assert r.status_code == 422


async def test_wrong_password_rejected(client):
    await signup(client, "a@example.com", "candidate")
    r = await client.post(
        "/api/v1/auth/login", json={"email": "a@example.com", "password": "nope-nope"}
    )
    assert r.status_code == 401


async def test_refresh_token_yields_working_access_token(client):
    await signup(client, "a@example.com", "candidate")
    tokens = (
        await client.post(
            "/api/v1/auth/login", json={"email": "a@example.com", "password": "password123"}
        )
    ).json()
    r = await client.post("/api/v1/auth/refresh", json={"refresh_token": tokens["refresh_token"]})
    assert r.status_code == 200
    me = await client.get(
        "/api/v1/accounts/me", headers={"Authorization": f"Bearer {r.json()['access_token']}"}
    )
    assert me.status_code == 200


async def test_access_token_cannot_be_used_to_refresh(client):
    await signup(client, "a@example.com", "candidate")
    tokens = (
        await client.post(
            "/api/v1/auth/login", json={"email": "a@example.com", "password": "password123"}
        )
    ).json()
    r = await client.post("/api/v1/auth/refresh", json={"refresh_token": tokens["access_token"]})
    assert r.status_code == 401


async def test_refresh_token_cannot_be_used_as_access(client):
    await signup(client, "a@example.com", "candidate")
    tokens = (
        await client.post(
            "/api/v1/auth/login", json={"email": "a@example.com", "password": "password123"}
        )
    ).json()
    r = await client.get(
        "/api/v1/accounts/me", headers={"Authorization": f"Bearer {tokens['refresh_token']}"}
    )
    assert r.status_code == 401


async def test_protected_route_requires_token(client):
    r = await client.get("/api/v1/accounts/me")
    assert r.status_code in (401, 403)
