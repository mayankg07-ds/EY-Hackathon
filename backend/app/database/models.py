from sqlalchemy import Column, String, Float, Integer, DateTime, Boolean, Enum, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()

class Customer(Base):
    __tablename__ = "customers"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pan = Column(String(10), unique=True, nullable=False, index=True)
    aadhar_last_4 = Column(String(4), nullable=False)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, index=True)
    phone = Column(String(20), nullable=False)
    kyc_verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class LoanApplication(Base):
    __tablename__ = "loan_applications"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    customer_id = Column(String(36), nullable=False, index=True)
    loan_amount = Column(Float, nullable=False)
    interest_rate = Column(Float, nullable=True) # Computed later
    tenure_months = Column(Integer, nullable=False)
    monthly_emi = Column(Float, nullable=True)
    status = Column(String(50), default="initiated", index=True)  # initiated, verified, underwriting, approved, rejected, sanctioned
    approval_reason = Column(Text, nullable=True)
    rejection_reason = Column(Text, nullable=True)
    credit_score = Column(Integer, nullable=True)
    dti_ratio = Column(Float, nullable=True)
    risk_score = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    approved_at = Column(DateTime, nullable=True)
    sanctioned_at = Column(DateTime, nullable=True)

class ConversationLog(Base):
    __tablename__ = "conversation_logs"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String(36), nullable=False, index=True)
    agent_name = Column(String(50), nullable=False)
    message_type = Column(String(50))  # "input", "output"
    message_content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
