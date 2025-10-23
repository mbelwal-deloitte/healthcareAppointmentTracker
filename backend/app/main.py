from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.session import engine
from app.db.base import Base
# Import models to ensure metadata is populated before create_all
from app.models import user as _user  # noqa: F401
from app.models import provider as _provider  # noqa: F401
from app.models import availability as _availability  # noqa: F401
from app.models import appointment as _appointment  # noqa: F401
from app.api.v1 import auth, providers, availability, appointments, ehr

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.backend_cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_v1_prefix = "/api/v1"
app.include_router(auth.router, prefix=api_v1_prefix)
app.include_router(providers.router, prefix=api_v1_prefix)
app.include_router(availability.router, prefix=api_v1_prefix)
app.include_router(appointments.router, prefix=api_v1_prefix)
app.include_router(ehr.router, prefix=api_v1_prefix)


@app.get("/health")
def health():
    return {"status": "ok", "env": settings.environment}
