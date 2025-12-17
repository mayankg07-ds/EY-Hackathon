from langchain.tools import Tool, tool
from typing import Dict, Any
from .conversation_state import ConversationState

# Note: We will implement the actual agent calls later when the agents are created.
# For now we define the structure.

async def call_sales_agent_func(context: ConversationState) -> Dict:
    """Delegate to Sales Agent"""
    # This will be replaced by actual agent invocation
    from .sales_agent import SalesAgent
    agent = SalesAgent()
    result = await agent.execute(context)
    return result.dict()

async def call_verification_agent_func(context: ConversationState) -> Dict:
    """Delegate to Verification Agent"""
    from .verification_agent import VerificationAgent
    agent = VerificationAgent()
    result = await agent.execute(context)
    return result.dict()

async def call_underwriting_agent_func(context: ConversationState) -> Dict:
    """Delegate to Underwriting Agent"""
    from .underwriting_agent import UnderwritingAgent
    agent = UnderwritingAgent()
    result = await agent.execute(context)
    return result.dict()

async def call_sanction_agent_func(context: ConversationState) -> Dict:
    """Delegate to Sanction Agent"""
    from .sanction_agent import SanctionAgent
    agent = SanctionAgent()
    result = await agent.execute(context)
    return result.dict()

def get_agent_tools():
    return [
        Tool(
            name="call_sales_agent",
            func=None, # Async tools need structured tool or coroutine handling
            coroutine=call_sales_agent_func,
            description="Call this agent when customer expresses interest in loan products or has questions about terms."
        ),
        Tool(
            name="call_verification_agent",
            func=None,
            coroutine=call_verification_agent_func,
            description="Call this agent when customer is ready to verify identity (KYC)."
        ),
        Tool(
            name="call_underwriting_agent",
            func=None,
            coroutine=call_underwriting_agent_func,
            description="Call this agent when KYC is verified and we need to check credit/eligibility."
        ),
        Tool(
            name="call_sanction_agent",
            func=None,
            coroutine=call_sanction_agent_func,
            description="Call this agent when loan is approved and we need to generate sanction letter."
        )
    ]
