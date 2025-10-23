from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.api.deps import get_db
from app.schemas.availability import AvailabilityCreate, AvailabilityRead
from app.services.availability import create_availability, list_availability

router = APIRouter(prefix="/availability", tags=["availability"])


@router.post("/", response_model=AvailabilityRead)
def create_availability_endpoint(payload: AvailabilityCreate, db: Session = Depends(get_db)):
    return create_availability(db, provider_id=payload.provider_id, date=payload.date, start_time=payload.start_time, end_time=payload.end_time)


@router.get("/{provider_id}", response_model=List[AvailabilityRead])
def list_availability_endpoint(provider_id: int, db: Session = Depends(get_db)):
    return list_availability(db, provider_id=provider_id)
