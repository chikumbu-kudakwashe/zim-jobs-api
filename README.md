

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
<!-- zimbabwe-jobs-api/
│
├── app/
│   ├── main.py
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── services/
│   ├── core/
│   └── db/
│
├── alembic/
├── tests/
├── requirements.txt
├── .env
└── README.md -->
```

---

## ⚙️ Installation & Setup

### 1. Clone the repo

```bash
git clone https://github.com/chikumbu-kudakwashe/zim-jobs-api.git
cd zim-jobs-api
```

### 2. Create virtual environment

```bash
python -m venv venv or uv venv
source venv/bin/activate   # Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup environment variables

Create a `.env` file:

```
DATABASE_URL=postgresql://user:password@localhost/dbname
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### 5. Run migrations

```bash
alembic upgrade head
```

### 6. Start the server

```bash
uvicorn app.main:app --reload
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

## 🔑 Example Endpoints

### Auth

```
POST /auth/register
POST /auth/login
```

### Jobs

```
GET    /jobs
POST   /jobs
GET    /jobs/{id}
PUT    /jobs/{id}
DELETE /jobs/{id}
```

### Applications

```
POST /applications
GET  /applications/me
```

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
