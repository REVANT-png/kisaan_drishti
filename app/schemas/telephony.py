from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class MissedCallPayload(BaseModel):
    CallSid: str = Field(..., description="Unique Call ID")
    From: str = Field(..., description="Caller Phone Number")
    To: str = Field(..., description="Toll-free Number Called")
    Status: str = Field(..., description="Call Status (missed/completed)")
    Timestamp: Optional[datetime] = None
    
    class Config:
        extra = "ignore" 

class CallInitiateRequest(BaseModel):
    phone_number: str
    
class CallResponse(BaseModel):
    status: str
    call_sid: str
