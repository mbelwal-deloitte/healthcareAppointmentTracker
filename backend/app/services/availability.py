from datetime import datetime, time
from sqlalchemy.orm import Session
from sqlalchemy import select, and_
from app.models.availability import Availability


def create_availability(db: Session, *, provider_id: int, date, start_time: time, end_time: time) -> Availability:
    availability = Availability(provider_id=provider_id, date=date, start_time=start_time, end_time=end_time)
    db.add(availability)
    db.commit()
    db.refresh(availability)
    return availability


def list_availability(db: Session, *, provider_id: int, date=None):
    stmt = select(Availability).where(Availability.provider_id == provider_id)
    if date is not None:
        stmt = stmt.where(Availability.date == date)
    return db.execute(stmt).scalars().all()
