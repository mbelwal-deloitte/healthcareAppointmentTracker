from datetime import datetime
from pydantic import BaseModel


class AvailabilityBase(BaseModel):
    provider_id: int
    start_time: datetime
    end_time: datetime
    slot_minutes: int = 30


class AvailabilityCreate(AvailabilityBase):
    pass


class AvailabilityRead(AvailabilityBase):
    id: int

    class Config:
        from_attributes = True
