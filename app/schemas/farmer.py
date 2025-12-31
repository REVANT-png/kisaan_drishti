from pydantic import BaseModel
from typing import Optional, List

class FarmerBase(BaseModel):
    phone_number: str
    name: Optional[str] = None
    language_preference: Optional[str] = "hi"

class FarmerCreate(FarmerBase):
    pass

class FarmerUpdate(BaseModel):
    name: Optional[str] = None
    language_preference: Optional[str] = None
    profile_completed: Optional[bool] = None

class FarmerResponse(FarmerBase):
    id: int
    is_registered: bool
    
    class Config:
        from_attributes = True
