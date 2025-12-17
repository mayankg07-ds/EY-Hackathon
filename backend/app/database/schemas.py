from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

class CustomerBase(BaseModel):
    name: str
    pan: str
    aadhar_last_4: str
    email: EmailStr
    phone: str

class CustomerCreate(CustomerBase):
    pass

class CustomerResponse(CustomerBase):
    id: str
    kyc_verified: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class ChatMessageRequest(BaseModel):
    session_id: str
    message: str

class ChatMessageResponse(BaseModel):
    session_id: str
    agent_response: str
    application_status: Optional[str] = None
    processing_time_ms: int = 0
