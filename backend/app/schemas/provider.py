from pydantic import BaseModel
from typing import Optional


class ProviderBase(BaseModel):
    specialty: Optional[str] = None
    bio: Optional[str] = None


class ProviderCreate(ProviderBase):
    user_id: int


class ProviderRead(ProviderBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True
