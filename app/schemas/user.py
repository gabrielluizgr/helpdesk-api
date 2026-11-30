from pydantic import BaseModel, EmailStr
from app.models.user import UserRole

class UserBase(BaseModel):
    name: str
    email: EmailStr
    role: UserRole = UserRole.CLIENT

class UserCreate(UserBase):
    hashed_password: str

class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True
