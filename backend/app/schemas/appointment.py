from datetime import datetime
from pydantic import BaseModel


class AppointmentBase(BaseModel):
    provider_id: int
    start_time: datetime
    end_time: datetime
    reason: str | None = None
    send_reminders: bool = True


class AppointmentCreate(AppointmentBase):
    patient_id: int


class AppointmentUpdate(BaseModel):
    start_time: datetime | None = None
    end_time: datetime | None = None
    status: str | None = None
    reason: str | None = None
    send_reminders: bool | None = None


class AppointmentRead(AppointmentBase):
    id: int
    patient_id: int
    status: str

    class Config:
        from_attributes = True
