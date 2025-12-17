from typing import List, Dict, Optional, Any
from pydantic import BaseModel, Field
from datetime import datetime

class ConversationState(BaseModel):
    """
    Maintains the complete state of a loan application conversation.
    """
    # Customer Identity
    customer_id: Optional[str] = None
    customer_name: Optional[str] = None
    
    # Loan Details
    loan_amount: Optional[float] = None
    loan_purpose: Optional[str] = None
    tenure_preferred: Optional[int] = None
    
    # Verification Status
    kyc_verified: bool = False
    pan_number: Optional[str] = None
    aadhar_number: Optional[str] = None
    
    # Credit Assessment
    credit_score: Optional[int] = None
    monthly_income: Optional[float] = None
    dti_ratio: Optional[float] = None
    eligibility_status: Optional[str] = None # "eligible", "rejected", "review"
    
    # Decision
    approval_decision: Optional[str] = None # "approved", "rejected"
    approval_reason: Optional[str] = None
    sanction_letter_path: Optional[str] = None
    
    # Conversation Tracking
    conversation_history: List[Dict[str, Any]] = Field(default_factory=list)
    agent_outputs: Dict[str, Any] = Field(default_factory=dict)
    current_step: str = "initiation" # initiation, sales, verification, underwriting, sanction, complete
    last_updated: datetime = Field(default_factory=datetime.utcnow)

    def add_message(self, role: str, content: str):
        self.conversation_history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.utcnow().isoformat()
        })
    
    def update_agent_output(self, agent_name: str, output: Any):
        self.agent_outputs[agent_name] = output
