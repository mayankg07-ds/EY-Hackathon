from typing import Dict, Any, List
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.pydantic_v1 import BaseModel, Field
import uuid
from datetime import datetime

from backend.config import settings
from .base_agent import WorkerAgent, AgentOutput
from .conversation_state import ConversationState
from .prompts import SANCTION_AGENT_SYSTEM_PROMPT

class SanctionAgentOutputModel(BaseModel):
    sanction_letter_generated: bool
    loan_account_number: str
    disbursement_date: str
    message_to_user: str

class SanctionAgent(WorkerAgent):
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.1
        )
        self.parser = JsonOutputParser(pydantic_object=SanctionAgentOutputModel)
        
        self.prompt = ChatPromptTemplate.from_messages([
             ("system", SANCTION_AGENT_SYSTEM_PROMPT + "\n\nOutput ONLY valid JSON matching this schema:\n{format_instructions}"),
             ("user", "{input_context}")
        ])

    async def execute(self, context: ConversationState) -> AgentOutput:
        try:
             # In a real app, we would generate a PDF here
            sanction_path = f"/tmp/sanction_{uuid.uuid4()}.pdf"
            
            chain = self.prompt | self.llm | self.parser
            
            input_data = {
                "context": context.json(),
                "input_context": f"Loan Approved. Details: Amount {context.loan_amount}, Status {context.eligibility_status}. Generate sanction details.",
                "format_instructions": self.parser.get_format_instructions()
            }
            
            result = await chain.ainvoke(input_data)
            
            # Update State
            if result.get("sanction_letter_generated"):
                context.sanction_letter_path = sanction_path
                context.current_step = "complete"
            
            return AgentOutput(
                agent_name="SanctionAgent",
                data=result,
                next_step="complete",
                message_to_user=result.get("message_to_user", "Congratulations! Your loan is sanctioned.")
            )

        except Exception as e:
            print(f"Sanction Agent Error: {e}")
            return AgentOutput(
                agent_name="SanctionAgent",
                data={"error": str(e)},
                message_to_user="I am finalizing your sanction letter."
            )

    async def validate_input(self, data: Dict[str, Any]) -> bool:
        return True
