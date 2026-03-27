from pydantic import BaseModel
from models import AppException

class UserCreate(BaseModel):   # As input request form
    name: str

class UserResponse(BaseModel):   # Output response which send to client
    id: int
    name: str

    class Config:
        from_attributes = True 