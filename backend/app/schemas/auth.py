from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
from datetime import datetime


class UserRegistrationRequest(BaseModel):
    email: EmailStr
    password: str
    full_name: str

    @field_validator('password')
    @classmethod
    def validate_password(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if len(v) > 128:  # Reasonable upper bound for security
            raise ValueError('Password must be less than 128 characters long')
        return v

    @field_validator('full_name')
    @classmethod
    def validate_full_name(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError('Full name cannot be empty')
        stripped = v.strip()
        if len(stripped) < 2:
            raise ValueError('Full name must be at least 2 characters long')
        if len(stripped) > 100:  # Reasonable limit
            raise ValueError('Full name must be less than 100 characters long')
        return stripped


class UserRegistrationResponse(BaseModel):
    id: int
    email: str
    full_name: str
    created_at: datetime
    message: str = "User registered successfully"

    class Config:
        from_attributes = True


class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None