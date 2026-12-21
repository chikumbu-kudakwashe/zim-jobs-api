from datetime import datetime, timedelta, timezone

from tests.conftest import JOB, signup


async def post_job(client, headers, **overrides):
    r = await client.post("/api/v1/jobs", json={**JOB, **overrides}, headers=headers)
    assert r.status_code == 201, r.text
    return r.json()


async def test_company_job_crud(client, company_headers):
    job = await post_job(client, company_headers)
    assert job["status"] == "Open"

    r = await client.put(
        f"/api/v1/jobs/{job['id']}", json={"title": "Senior Engineer"}, headers=company_headers
    )
    assert r.json()["title"] == "Senior Engineer"
    assert r.json()["city"] == "Harare"

    assert (await client.get(f"/api/v1/jobs/{job['id']}")).status_code == 200
    assert (await client.delete(f"/api/v1/jobs/{job['id']}", headers=company_headers)).status_code == 204
    assert (await client.get(f"/api/v1/jobs/{job['id']}")).status_code == 404


async def test_candidate_cannot_post_job(client, candidate_headers):
    r = await client.post("/api/v1/jobs", json=JOB, headers=candidate_headers)
    assert r.status_code == 403


async def test_inverted_salary_range_rejected(client, company_headers):
    r = await client.post(
        "/api/v1/jobs", json={**JOB, "salary_min": 900, "salary_max": 100}, headers=company_headers
    )
    assert r.status_code == 422


async def test_company_cannot_modify_another_companys_job(client, company_headers):
    job = await post_job(client, company_headers)
    other = await signup(client, "other@example.com", "company")
    await client.post(
        "/api/v1/companies/me",
        json={"name": "Other", "industry": "Mining", "province": "Bulawayo"},
        headers=other,
    )
    assert (
        await client.put(f"/api/v1/jobs/{job['id']}", json={"title": "x"}, headers=other)
    ).status_code == 403
    assert (await client.delete(f"/api/v1/jobs/{job['id']}", headers=other)).status_code == 403


async def test_search_filters_and_pagination(client, company_headers):
    await post_job(client, company_headers, title="Dev A", city="Harare", salary_min=500, salary_max=1000)
    await post_job(
        client, company_headers, title="Miner", industry="Mining", city="Bulawayo",
        province="Bulawayo", salary_min=200, salary_max=400,
    )
    await post_job(client, company_headers, title="Dev B", city="Harare", salary_min=1500, salary_max=2000)

    def titles(r):
        return sorted(j["title"] for j in r.json()["items"])

    assert titles(await client.get("/api/v1/jobs", params={"city": "harare"})) == ["Dev A", "Dev B"]
    assert titles(await client.get("/api/v1/jobs", params={"industry": "Mining"})) == ["Miner"]
    assert titles(await client.get("/api/v1/jobs", params={"q": "dev"})) == ["Dev A", "Dev B"]
    # overlap semantics: job range must intersect [1200, 3000]
    assert titles(await client.get("/api/v1/jobs", params={"salary_min": 1200})) == ["Dev B"]
    assert titles(await client.get("/api/v1/jobs", params={"salary_max": 300})) == ["Miner"]

    page = (await client.get("/api/v1/jobs", params={"limit": 2, "offset": 2})).json()
    assert page["total"] == 3 and len(page["items"]) == 1


async def test_draft_closed_and_expired_jobs_are_not_public(client, company_headers):
    draft = await post_job(client, company_headers, status="Draft")
    expired = await post_job(
        client, company_headers, expires_at=(datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
    )
    live = await post_job(client, company_headers)

    listed = (await client.get("/api/v1/jobs")).json()
    assert [j["id"] for j in listed["items"]] == [live["id"]]
    assert (await client.get(f"/api/v1/jobs/{draft['id']}")).status_code == 404
    assert (await client.get(f"/api/v1/jobs/{expired['id']}")).status_code == 404

    mine = (await client.get("/api/v1/jobs/mine", headers=company_headers)).json()
    assert len(mine) == 3


async def test_timezone_aware_expiry_is_accepted(client, company_headers):
    future = (datetime.now(timezone.utc) + timedelta(days=3)).isoformat()
    job = await post_job(client, company_headers, expires_at=future)
    assert (await client.get(f"/api/v1/jobs/{job['id']}")).status_code == 200
