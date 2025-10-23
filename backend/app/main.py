from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.session import init_models
from app.api.v1.endpoints import auth, appointments, providers, availability
from fastapi import APIRouter

app = FastAPI(title=settings.PROJECT_NAME)

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "*" if settings.ENV != "production" else "",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o for o in origins if o],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_router = APIRouter()
api_router.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
api_router.include_router(appointments.router, prefix=f"{settings.API_V1_STR}/appointments", tags=["appointments"])
api_router.include_router(providers.router, prefix=f"{settings.API_V1_STR}/providers", tags=["providers"])
api_router.include_router(availability.router, prefix=f"{settings.API_V1_STR}/availability", tags=["availability"])

app.include_router(api_router)


@app.on_event("startup")
async def on_startup() -> None:
    await init_models()
