from fastapi import FastAPI
from app.api_routes.accounts import accounts_router
from app.api_routes.applications import applications_router
from app.api_routes.auth import auth_router
from app.api_routes.candidates import candidates_router
from app.api_routes.companies import companies_router
from app.api_routes.jobs import jobs_router

app = FastAPI(
    title="ZimJobs API — National Job Board",
    summary="A centralized REST API designed to modernize the Zimbabwean job market by bridging the gap between social media-based recruitment and programmatic job distribution.",
    description="""
## Overview
The **ZimJobBoard API** provides a robust, centralized infrastructure for Zimbabwe's employment ecosystem. Currently, the local market suffers from fragmented job data hidden within WhatsApp groups and Facebook posts. This API empowers developers and companies to expose, search, and manage vacancies programmatically.

## Key Features
*   **Unified Job Board**: A single source of truth for vacancies across Zimbabwe.
*   **Granular Search**: Advanced filtering by **Location**, **Industry**, and **Salary Range** with built-in pagination.
*   **Dual-Role Authentication**: Secure **JWT-based** access for both **Companies** (to manage postings) and **Candidates** (to manage profiles and applications).
*   **Full CRUD Support**: Complete lifecycle management for company registrations, job listings, and candidate resumes.

## Target Audience
- **Companies**: Looking to automate their recruitment pipeline.
- **Job Seekers**: Seeking a structured way to discover opportunities.
- **Developers**: Building job aggregators or local talent platforms.

## Getting Started
To begin using the API, register as either a **Company** or a **Candidate** to receive your access token.
    """,
    version="1.0.0"
)


for router, prefix in (
    (auth_router, "/api/v1/auth"),
    (accounts_router, "/api/v1/accounts"),
    (candidates_router, "/api/v1/candidates"),
    (companies_router, "/api/v1/companies"),
    (jobs_router, "/api/v1/jobs"),
    (applications_router, "/api/v1/applications"),
):
    app.include_router(router, prefix=prefix)


@app.get('/health/')
def check_health():
    return {
        "message": "Api is healthy"
    }
