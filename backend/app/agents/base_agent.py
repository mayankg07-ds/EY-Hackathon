from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
from .conversation_state import ConversationState
from pydantic import BaseModel

class AgentOutput(BaseModel):
    """Standardized output for all agents"""
    data: Dict[str, Any]
    next_step: Optional[str] = None
    agent_name: str
    message_to_user: Optional[str] = None

class WorkerAgent(ABC):
    """
    Abstract base class for all worker agents in the Fin.AI system.
    """
    
    @abstractmethod
    async def execute(self, context: ConversationState) -> AgentOutput:
        """
        Execute the agent's core logic based on the conversation state.
        """
        pass
    
    @abstractmethod
    async def validate_input(self, data: Dict[str, Any]) -> bool:
        """
        Validate if the necessary input data is present and correct.
        """
        pass
    
    @abstractmethod
    def get_system_prompt(self) -> str:
        """
        Return the system prompt for this agent.
        """
        pass
