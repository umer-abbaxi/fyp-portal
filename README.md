# FYP SyncHub - Full-Stack Production Package (FastAPI + PostgreSQL)

This package contains the complete production-grade backend and architectural integration for actual university FYP deployment.

## Tech Stack
- **API Framework**: FastAPI 0.110+ (Python 3.11)
- **Database**: PostgreSQL 16 with SQLAlchemy 2.0 ORM
- **Containerization**: Docker Compose (multi-service stack)
- **Frontend**: FYP SyncHub Web Client (with REST API synchronization & offline fallback)

## 1-Command Startup
```bash
docker compose up --build
```

- **Interactive API Swagger UI**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/
- **PostgreSQL Connection**: `postgresql://fyp_user:fyp_secret_pass@localhost:5432/fyp_portal_db`

## Direct Local Run (Without Docker)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```
