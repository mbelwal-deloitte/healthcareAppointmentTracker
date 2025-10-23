from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api.deps import get_db
from app.schemas.provider import ProviderCreate, ProviderRead
from app.models.provider import Provider

router = APIRouter(prefix="/providers", tags=["providers"])


@router.post("/", response_model=ProviderRead)
def create_provider(provider_in: ProviderCreate, db: Session = Depends(get_db)):
    provider = Provider(user_id=provider_in.user_id, specialty=provider_in.specialty, bio=provider_in.bio)
    db.add(provider)
    db.commit()
    db.refresh(provider)
    return provider


@router.get("/", response_model=List[ProviderRead])
def list_providers(db: Session = Depends(get_db)):
    return db.query(Provider).all()
