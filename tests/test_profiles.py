from tests.conftest import CANDIDATE, COMPANY, signup


async def test_candidate_profile_lifecycle(client, candidate_headers):
    r = await client.get("/api/v1/candidates/me", headers=candidate_headers)
    assert r.json()["full_name"] == CANDIDATE["full_name"]
    r = await client.put(
        "/api/v1/candidates/me", json={"skills": "Rust"}, headers=candidate_headers
    )
    assert r.json()["skills"] == "Rust"
    assert r.json()["city"] == "Harare"


async def test_second_candidate_profile_rejected(client, candidate_headers):
    r = await client.post("/api/v1/candidates/me", json=CANDIDATE, headers=candidate_headers)
    assert r.status_code == 400


async def test_company_cannot_create_candidate_profile(client, company_headers):
    r = await client.post("/api/v1/candidates/me", json=CANDIDATE, headers=company_headers)
    assert r.status_code == 403


async def test_company_profile_lifecycle(client, company_headers):
    me = (await client.get("/api/v1/companies/me", headers=company_headers)).json()
    assert me["is_verified"] is False
    r = await client.put(
        "/api/v1/companies/me", json={"website": "https://lazarex.africa"}, headers=company_headers
    )
    assert r.json()["website"] == "https://lazarex.africa"
    public = await client.get(f"/api/v1/companies/{me['id']}")
    assert public.status_code == 200


async def test_company_name_must_be_unique(client, company_headers):
    other = await signup(client, "other@example.com", "company")
    r = await client.post("/api/v1/companies/me", json=COMPANY, headers=other)
    assert r.status_code == 400
