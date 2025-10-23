# Healthcare Appointment Tracker

A secure, scalable system for patients to book, reschedule, and cancel appointments with healthcare providers, with automated reminders and provider availability management.

## Tech Stack
- Backend: Python 3.11, FastAPI, SQLAlchemy (async), Alembic
- Worker/Scheduler: Celery + Redis
- Frontend: React + Vite + TypeScript
- Database: PostgreSQL 16
- Infra: Docker Compose (local); targets AWS/Azure

## Key Features
- Patient and provider accounts with JWT auth
- Provider availability windows and slot management
- Book, reschedule, cancel appointments with conflict checks
- Reminder scheduler (Celery) with stubs for email/SMS
- EHR integration stub (FHIR)

## Non-Functional Requirements
- Security: Follows HIPAA-aligned patterns (JWT, least privilege, PII separation, .env)
- Scalability: Horizontally scalable API/worker, stateless services, Redis-backed tasks
- Performance: Web <3s, API 1–2s, SQL <500ms (indexes on time/provider)
- Reliability: Deterministic scheduling and retryable reminders

## Getting Started (Local)
1. Copy environment example file and adjust secrets:
   ```bash
   cp .env.example .env
   ```
2. Start services with Docker Compose (if available):
   ```bash
   docker compose -f docker/docker-compose.yml up --build
   ```
3. API docs: `http://localhost:8000/docs`
4. Frontend: `http://localhost:5173`

If Docker is unavailable, run services manually:
```bash
# Backend
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt
export $(grep -v '^#' .env | xargs)
uvicorn app.main:app --host 0.0.0.0 --port 8000 --app-dir backend

# Frontend
cd frontend && npm install && npm run dev -- --host
```

## API Overview
- `POST /api/v1/auth/register` – register (patient/provider)
- `POST /api/v1/auth/login` – OAuth2 password flow
- `GET /api/v1/providers/` – list providers
- `GET/POST /api/v1/availability/` – list/create availability (provider)
- `GET/POST/PATCH/DELETE /api/v1/appointments` – manage appointments

## Security Notes
- Set strong `JWT_SECRET_KEY` in production
- Use HTTPS and secure cookie storage on web
- Limit PII in logs; rotate secrets; configure CORS

## Roadmap
- Multi-clinic tenancy and RBAC
- Rate limiting and audit logs
- Notification channels (email/SMS) providers
- Robust EHR (FHIR) integration and data mapping
