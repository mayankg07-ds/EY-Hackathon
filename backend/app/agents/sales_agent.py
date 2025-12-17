from typing import Dict, Any, List
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field

from backend.config import settings
from .base_agent import WorkerAgent, AgentOutput
from .conversation_state import ConversationState
from .prompts import SALES_AGENT_SYSTEM_PROMPT

class SalesAgentOutputModel(BaseModel):
    engagement_status: str = Field(description="interested, considering, or objection_raised")
    product_recommended: str = Field(description="personal_loan, salary_advance, or custom")
    loan_amount_discussed: float = Field(default=0.0)
    tenure_preferred: int = Field(default=0)
    customer_objections: List[str] = Field(default_factory=list)
    readiness_to_apply: bool = Field(description="True if customer says yes to proceeding")
    confidence_score: float = Field(description="0-1: How likely to convert")
    message_to_user: str = Field(description="Response to say to the user")

class SalesAgent(WorkerAgent):
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.7 # Higher temperature for conversational engagement
        )
        self.parser = JsonOutputParser(pydantic_object=SalesAgentOutputModel)
        
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", SALES_AGENT_SYSTEM_PROMPT + "\n\nOutput ONLY valid JSON matching this schema:\n{format_instructions}"),
            ("user", "{input_context}")
        ])

    async def execute(self, context: ConversationState) -> AgentOutput:
        # Prepare context for the agent
        # We need to pass the conversation history relevant to sales
        # For simplicity, we pass the entire context summary
        
        try:
            chain = self.prompt | self.llm | self.parser
            
            # Format inputs
            input_data = {
                "context": context.json(),
                "input_context": f"Current Conversation History: {context.conversation_history[-5:] if context.conversation_history else 'No history'}",
                "format_instructions": self.parser.get_format_instructions()
            }
            
            result = await chain.ainvoke(input_data)
            
            # Update state with extracted info
            if result.get("readiness_to_apply"):
                 context.current_step = "verification"
            
            if result.get("loan_amount_discussed"):
                context.loan_amount = result["loan_amount_discussed"]
            
            if result.get("tenure_preferred"):
                context.tenure_preferred = result["tenure_preferred"]

            return AgentOutput(
                agent_name="SalesAgent",
                data=result,
                next_step="verification" if result.get("readiness_to_apply") else "sales",
                message_to_user=result.get("message_to_user", "")
            )
            
        except Exception as e:
            print(f"Sales Agent Error: {e}")
            return AgentOutput(
                agent_name="SalesAgent",
                data={"error": str(e)},
                message_to_user="I can help you with personal loans. Could you tell me how much you are looking for?"
            )

    async def validate_input(self, data: Dict[str, Any]) -> bool:
        return True
