from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # API Configuration
    API_TITLE: str = "Fin.AI API"
    API_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Database
    # Using defaults for local dev if not set
    DATABASE_URL: str = "sqlite:///./sql_app.db" # Default to sqlite for local dev ease if not provided
    REDIS_URL: str = "redis://localhost:6379"
    
    # Google AI
    GOOGLE_API_KEY: str = "dummy_key" # Placeholder
    GEMINI_MODEL: str = "gemini-2.0-flash-exp"
    
    # LangSmith
    LANGSMITH_API_KEY: Optional[str] = None
    LANGSMITH_PROJECT: str = "fin-ai-production"
    
    # External APIs
    CRM_API_URL: str = "http://mock-crm-api"
    CRM_API_KEY: str = "mock_key"
    CREDIT_BUREAU_API_URL: str = "http://mock-credit-api"
    CREDIT_BUREAU_API_KEY: str = "mock_key"
    KYC_API_URL: str = "http://mock-kyc-api"
    KYC_API_KEY: str = "mock_key"
    
    # Service Configuration
    LOAN_MIN_AMOUNT: float = 50000
    LOAN_MAX_AMOUNT: float = 2500000
    MIN_TENURE_MONTHS: int = 12
    MAX_TENURE_MONTHS: int = 60
    BASE_INTEREST_RATE: float = 7.5
    PROCESSING_FEE_PERCENT: float = 2.5
    
    # Thresholds
    MAX_DTI_RATIO: float = 0.50
    MIN_CREDIT_SCORE: int = 600
    MIN_EMPLOYMENT_YEARS: int = 1
    
    class Config:
        env_file = ".env"
        case_sensitive = True
        extra = "ignore" # Allow extra fields in env file

settings = Settings()
