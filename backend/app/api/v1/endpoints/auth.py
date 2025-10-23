from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi.security import OAuth2PasswordRequestForm

from app.db.session import get_db
from app.models.user import User
from app.core.security import verify_password, create_access_token, get_password_hash
from app.schemas.auth import Token
from app.schemas.user import UserCreate
from app.models.patient import PatientProfile
from app.models.provider import ProviderProfile

router = APIRouter()


@router.post("/login", response_model=Token)
async def login_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db),
) -> Token:
    result = await db.execute(select(User).where(User.email == form_data.username))
    user = result.scalar_one_or_none()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect email or password")
    access_token = create_access_token(user.id)
    return Token(access_token=access_token)


@router.post("/register", response_model=Token)
async def register_user(payload: UserCreate, db: AsyncSession = Depends(get_db)) -> Token:
    result = await db.execute(select(User).where(User.email == payload.email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(
        email=payload.email,
        full_name=payload.full_name,
        role=payload.role,
        hashed_password=get_password_hash(payload.password),
    )
    db.add(user)
    await db.flush()

    # Create role-specific profile
    if payload.role == "provider":
        provider = ProviderProfile(user_id=user.id, specialty="General")
        db.add(provider)
    else:
        patient = PatientProfile(user_id=user.id)
        db.add(patient)

    await db.commit()
    await db.refresh(user)
    token = create_access_token(user.id)
    return Token(access_token=token)
