from typing import Dict, Any, List, Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field

from backend.config import settings
from .base_agent import WorkerAgent, AgentOutput
from .conversation_state import ConversationState
from .prompts import UNDERWRITING_AGENT_SYSTEM_PROMPT

class UnderwritingAgentOutputModel(BaseModel):
    credit_score: int
    monthly_income: float
    dti_ratio: float
    risk_score: float
    eligibility_status: str = Field(description="approved, approved_lower_amount, declind, manual_review")
    approved_loan_amount: float
    interest_rate: float
    monthly_emi: float
    tenure_months: int
    eligibility_reasons: List[str]
    message_to_user: str

class UnderwritingAgent(WorkerAgent):
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.2
        )
        self.parser = JsonOutputParser(pydantic_object=UnderwritingAgentOutputModel)
        
        self.prompt = ChatPromptTemplate.from_messages([
             ("system", UNDERWRITING_AGENT_SYSTEM_PROMPT + "\n\nOutput ONLY valid JSON matching this schema:\n{format_instructions}"),
             ("user", "{input_context}")
        ])

    async def execute(self, context: ConversationState) -> AgentOutput:
        try:
            # Mock Logic for Credit Check (External API would go here)
            # If we were strictly using the LLM for reasoning:
            
            chain = self.prompt | self.llm | self.parser
            
            # Enrich context with mock credit data if not present
            mock_credit_data = ""
            if not context.credit_score:
                # In real app, call Bureau API here
                mock_credit_data = f"""
                [SYSTEM INJECTED DATA FROM CREDIT BUREAU]
                PAN: {context.pan_number}
                Credit Score: 780
                Existing EMI: 15000
                Credit History: 48 months
                """
            
            input_data = {
                "context": context.json(),
                "input_context": f"Current Conversation History: {context.conversation_history[-5:]}\n{mock_credit_data}",
                "format_instructions": self.parser.get_format_instructions()
            }
            
            result = await chain.ainvoke(input_data)
            
            # Update State
            if result.get("eligibility_status") == "approved":
                context.eligibility_status = "approved"
                context.approval_decision = "approved"
                context.loan_amount = result.get("approved_loan_amount")
                context.current_step = "sanction"
            elif result.get("eligibility_status") == "declined":
                context.eligibility_status = "declined"
                context.approval_decision = "rejected"
                context.current_step = "complete"
            
            context.risk_score = result.get("risk_score")
            
            return AgentOutput(
                agent_name="UnderwritingAgent",
                data=result,
                next_step="sanction" if result.get("eligibility_status") == "approved" else "complete",
                message_to_user=result.get("message_to_user", "I've assessed your profile.")
            )
            
        except Exception as e:
            print(f"Underwriting Agent Error: {e}")
            return AgentOutput(
                agent_name="UnderwritingAgent",
                data={"error": str(e)},
                message_to_user="I am reviewing your credit profile. Please bear with me."
            )

    async def validate_input(self, data: Dict[str, Any]) -> bool:
        return True
