from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: str


class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str
    role: str = "patient"


class UserRead(UserBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True
