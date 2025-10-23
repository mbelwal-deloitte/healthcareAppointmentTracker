from pydantic import BaseModel
from datetime import datetime
from typing import Optional


class AppointmentBase(BaseModel):
    start_at: datetime
    end_at: datetime
    notes: Optional[str] = None


class AppointmentCreate(AppointmentBase):
    provider_id: int
    patient_id: Optional[int] = None


class AppointmentUpdate(BaseModel):
    start_at: Optional[datetime] = None
    end_at: Optional[datetime] = None
    notes: Optional[str] = None
    status: Optional[str] = None
    reschedule_reason: Optional[str] = None


class AppointmentRead(AppointmentBase):
    id: int
    patient_id: int
    provider_id: int
    status: str
    reschedule_reason: Optional[str] = None

    class Config:
        from_attributes = True
