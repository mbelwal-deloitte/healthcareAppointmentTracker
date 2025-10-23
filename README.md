# Healthcare Appointment Tracker

A HIPAA-conscious appointment scheduling system enabling patients to book, reschedule, and cancel appointments with healthcare providers. Includes availability management, automated reminders, and an EHR integration stub.

## Tech Stack
- Backend: Python 3.12, FastAPI, SQLAlchemy, Celery, Redis, PostgreSQL
- Frontend: React (Vite)
- Infra: Docker Compose (Postgres, Redis, Backend, Worker, Frontend)

## Quick Start

```bash
# From repository root
docker compose up --build
# Open API: http://localhost:8000/docs
# Frontend: http://localhost:5173
```

## API Highlights
- Auth: register, login (JWT)
- Providers: create, list
- Availability: create, list
- Appointments: create, reschedule, cancel, list-my
- EHR: patient summary (stub)

## Non-Functional Considerations
- Security: JWT, least-privilege models; use TLS and proper secrets in production. Ensure HIPAA controls (audit logging, access control, data encryption at rest and transit).
- Scalability: Stateless API; horizontal scale with DB connection pooling and Celery workers; multi-clinic support via provider/user scoping.
- Performance: Typical response targets: Web < 3s, API 1–2s, SQL < 500ms. Add indices as needed and cache read-heavy endpoints.
- Reliability: Schedule overlap prevention; periodic reminder job; use retries for notification delivery.

## Environment Variables
- `SQL_ALCHEMY_DATABASE_URI` e.g. `postgresql+psycopg://user:pass@host:5432/db`
- `SECRET_KEY` JWT signing key
- `BACKEND_CORS_ORIGINS` JSON list
- `REDIS_URL`, `CELERY_BROKER_URL`, `CELERY_RESULT_BACKEND`

## Development
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
uvicorn app.main:app --reload --app-dir backend
```

## Notes
- For real EHRs, integrate with FHIR (e.g., SMART on FHIR) and enforce security scopes.
- Add Alembic migrations in production.
