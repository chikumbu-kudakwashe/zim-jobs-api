

# Zimbabwe Jobs API

*A Centralized Job Board API for Zimbabwe*

## 🌍 Problem Statement

Zimbabwe lacks a centralized, structured job board with a public API.

Job seekers currently rely on:

* WhatsApp groups
* Facebook posts
* Informal networks

This creates:

* ❌ Fragmented job information
* ❌ No standard way to search/filter jobs
* ❌ No automation for companies or developers

---

## 💡 Solution

This project provides a **fully documented REST API** that:

* Enables companies to **register and post jobs**
* Allows candidates to **create profiles and apply**
* Supports **search, filtering, and pagination**
* Provides **secure authentication using JWT**
* Exposes **interactive API documentation (Swagger UI)**

---

## 🧱 Features

### 🔐 Authentication

* JWT-based authentication (for both companies and candidates)
* Secure login and registration
* Role-based access

### 🏢 Company Management

* Company registration & login
* Profile management
* Post, update, delete job listings

### 👤 Candidate System

* Candidate registration & login
* Profile creation (skills, experience, etc.)
* Apply to jobs

### 💼 Job Management

* Create, read, update, delete (CRUD)
* Job categories and industries
* Salary ranges

### 🔍 Search & Filtering

* Filter by:

  * Location
  * Industry
  * Salary range
* Pagination for performance

### 📄 API Documentation

* Auto-generated Swagger UI
* Live API testing directly from browser

---

## 🛠️ Tech Stack

* **Backend Framework:** FastAPI
* **Database:** PostgreSQL
* **ORM:** SQLAlchemy
* **Data Validation:** Pydantic
* **Authentication:** JWT (`python-jose`)
* **Migrations:** Alembic
* **Deployment:** Railway

---

## 📂 Project Structure

```
app/
├── main.py          # FastAPI app + router registration
├── config.py        # env settings
├── database.py      # async engine / session
├── dependencies.py  # auth + role dependencies
├── security.py      # password hashing, JWT
├── models/          # SQLAlchemy models
├── schemas/         # Pydantic schemas
└── api_routes/      # accounts, auth, candidates, companies, jobs, applications
migrations/          # Alembic
tests/               # pytest (HTTP-level, in-memory SQLite)
```

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/chikumbu-kudakwashe/zim-jobs-api.git
cd zim-jobs-api
uv sync
```

Create a `.env` file (see `.env.example`):

```
DATABASE_URL=postgresql://user:password@localhost/dbname
SECRET_KEY=a-long-random-string
DEBUG=false
```

`SECRET_KEY` is required. A plain `postgresql://` URL is rewritten to use the asyncpg driver automatically.

```bash
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Run the tests:

```bash
uv run pytest
```

---

## 📡 API Documentation

Once running locally:

```
http://127.0.0.1:8000/docs
```

### 🌐 Live Demo (Production)

👉 *Add your Railway deployed link here*
Example:

```
https://zimbabwe-jobs-api.up.railway.app/docs
```

---

## 🔑 Endpoints (all under `/api/v1`)

| Area | Endpoints |
|---|---|
| Auth | `POST /auth/login`, `POST /auth/refresh` |
| Accounts | `POST /accounts/create` (role: `candidate` or `company`), `GET /accounts/me` |
| Candidates | `POST/GET/PUT /candidates/me` |
| Companies | `POST/GET/PUT /companies/me`, `GET /companies/{id}` |
| Jobs | `GET /jobs` (filters: `q, city, province, industry, job_type, salary_min, salary_max, limit, offset`), `POST /jobs`, `GET /jobs/mine`, `GET/PUT/DELETE /jobs/{id}`, `GET /jobs/{id}/applications` |
| Applications | `POST /applications`, `GET /applications/me`, `PATCH /applications/{id}/status` |

Send `Authorization: Bearer <access_token>` on protected routes. Access tokens last 15 minutes; use the refresh token to get a new one.

---

## 📈 Future Improvements

* 📱 Frontend (React or Mobile App)
* 🔔 Email notifications for job alerts
* 🤖 AI job recommendations
* 📊 Analytics dashboard for companies
* 🌍 Integration with external job platforms

---

## 🎯 Portfolio Value

This project demonstrates:

* Real-world **problem solving (local context)**
* Clean API design and architecture
* Authentication and security
* Database modeling and migrations
* Production deployment

👉 Recruiters can test the API instantly via Swagger UI.

---

## 🤝 Contributing

Contributions are welcome. Feel free to fork the repo and submit a PR.

---

## 📜 License

MIT License

---

## 👨‍💻 Author

**Kudakwashe Chikumbu**
vachikumbu.com
Backend Engineer • Robotics Developer • AI & ML Engineer
