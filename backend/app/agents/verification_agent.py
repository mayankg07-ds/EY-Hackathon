from typing import Dict, Any, List
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field

from backend.config import settings
from .base_agent import WorkerAgent, AgentOutput
from .conversation_state import ConversationState
from .prompts import VERIFICATION_AGENT_SYSTEM_PROMPT

class VerificationAgentOutputModel(BaseModel):
    kyc_verified: bool
    customer_pan: str = Field(description="Extracted PAN number")
    customer_aadhar: str = Field(description="Extracted Aadhar number (masked/last 4)")
    address_verified: bool
    compliance_status: str
    message_to_user: str
    missing_info: List[str] = Field(description="List of missing details: PAN, Aadhar, etc.")

class VerificationAgent(WorkerAgent):
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.1 # Low temp for data extraction
        )
        self.parser = JsonOutputParser(pydantic_object=VerificationAgentOutputModel)
        
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", VERIFICATION_AGENT_SYSTEM_PROMPT + "\n\nOutput ONLY valid JSON matching this schema:\n{format_instructions}"),
            ("user", "{input_context}")
        ])

    async def execute(self, context: ConversationState) -> AgentOutput:
        try:
            chain = self.prompt | self.llm | self.parser
            
            input_data = {
                "context": context.json(),
                "input_context": f"Current Conversation History: {context.conversation_history[-5:]}",
                "format_instructions": self.parser.get_format_instructions()
            }
            
            result = await chain.ainvoke(input_data)
            
            # Simulate External API Call for KYC
            if result.get("customer_pan") and len(result["customer_pan"]) == 10:
                # In real app, call CRM API here
                result["kyc_verified"] = True
                result["compliance_status"] = "compliant"
            
            # Update State
            if result.get("kyc_verified"):
                context.kyc_verified = True
                context.pan_number = result.get("customer_pan")
                context.current_step = "underwriting"
            
            return AgentOutput(
                agent_name="VerificationAgent",
                data=result,
                next_step="underwriting" if result.get("kyc_verified") else "verification",
                message_to_user=result.get("message_to_user", "I need to verify your identity. Please provide your PAN number.")
            )
            
        except Exception as e:
            print(f"Verification Agent Error: {e}")
            return AgentOutput(
                agent_name="VerificationAgent",
                data={"error": str(e)},
                message_to_user="Could you please provide your PAN number for verification?"
            )

    async def validate_input(self, data: Dict[str, Any]) -> bool:
        return True
