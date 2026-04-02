from pydantic import BaseModel, EmailStr, field_serializer
from datetime import datetime


class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    created_at: datetime

    model_config = {
        "from_attributes": True
    }  # Necessário para converter o modelo SQLAlchemy em um modelo Pydantic

    @field_serializer("created_at")
    def serialize_created_at(self, value: datetime) -> str:
        """Convert datetime to human‑readable string.

        `value` is the original `created_at` datetime coming from the ORM;
        the method returns a formatted string like ``"28/02/2026 14:30:05"``.
        """
        return value.strftime("%d/%m/%Y %H:%M:%S")


class UserLogin(BaseModel):
    email: EmailStr
    password: str
