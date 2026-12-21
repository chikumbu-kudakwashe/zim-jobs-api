from tests.conftest import JOB, signup


async def make_job(client, company_headers):
    return (await client.post("/api/v1/jobs", json=JOB, headers=company_headers)).json()


async def test_candidate_applies_and_sees_application(client, company_headers, candidate_headers):
    job = await make_job(client, company_headers)
    r = await client.post(
        "/api/v1/applications",
        json={"job_id": job["id"], "cover_letter": "Hire me"},
        headers=candidate_headers,
    )
    assert r.status_code == 201
    assert r.json()["status"] == "Applied"

    mine = (await client.get("/api/v1/applications/me", headers=candidate_headers)).json()
    assert [a["job_id"] for a in mine] == [job["id"]]


async def test_cannot_apply_twice(client, company_headers, candidate_headers):
    job = await make_job(client, company_headers)
    body = {"job_id": job["id"]}
    await client.post("/api/v1/applications", json=body, headers=candidate_headers)
    r = await client.post("/api/v1/applications", json=body, headers=candidate_headers)
    assert r.status_code == 409


async def test_cannot_apply_to_closed_job(client, company_headers, candidate_headers):
    job = await make_job(client, company_headers)
    await client.put(f"/api/v1/jobs/{job['id']}", json={"status": "Closed"}, headers=company_headers)
    r = await client.post(
        "/api/v1/applications", json={"job_id": job["id"]}, headers=candidate_headers
    )
    assert r.status_code == 404


async def test_company_cannot_apply(client, company_headers):
    job = await make_job(client, company_headers)
    r = await client.post("/api/v1/applications", json={"job_id": job["id"]}, headers=company_headers)
    assert r.status_code == 403


async def test_company_reviews_applications_and_updates_status(
    client, company_headers, candidate_headers
):
    job = await make_job(client, company_headers)
    app_id = (
        await client.post(
            "/api/v1/applications", json={"job_id": job["id"]}, headers=candidate_headers
        )
    ).json()["id"]

    received = (
        await client.get(f"/api/v1/jobs/{job['id']}/applications", headers=company_headers)
    ).json()
    assert [a["id"] for a in received] == [app_id]

    r = await client.patch(
        f"/api/v1/applications/{app_id}/status", json={"status": "Hired"}, headers=company_headers
    )
    assert r.json()["status"] == "Hired"

    bad = await client.patch(
        f"/api/v1/applications/{app_id}/status", json={"status": "Nonsense"}, headers=company_headers
    )
    assert bad.status_code == 422


async def test_other_company_cannot_see_or_change_applications(
    client, company_headers, candidate_headers
):
    job = await make_job(client, company_headers)
    app_id = (
        await client.post(
            "/api/v1/applications", json={"job_id": job["id"]}, headers=candidate_headers
        )
    ).json()["id"]
    other = await signup(client, "other@example.com", "company")
    await client.post(
        "/api/v1/companies/me",
        json={"name": "Other", "industry": "Mining", "province": "Bulawayo"},
        headers=other,
    )
    assert (
        await client.get(f"/api/v1/jobs/{job['id']}/applications", headers=other)
    ).status_code == 403
    assert (
        await client.patch(
            f"/api/v1/applications/{app_id}/status", json={"status": "Hired"}, headers=other
        )
    ).status_code == 404
