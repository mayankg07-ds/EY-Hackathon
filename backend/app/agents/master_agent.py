from typing import Dict, Any, List
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

from backend.config import settings
from .conversation_state import ConversationState
from .agent_tools import get_agent_tools
from .prompts import MASTER_AGENT_SYSTEM_PROMPT

class MasterAgent:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=settings.GEMINI_MODEL,
            google_api_key=settings.GOOGLE_API_KEY,
            temperature=0.3
        )
        self.tools = get_agent_tools()
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", MASTER_AGENT_SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        self.agent = create_tool_calling_agent(self.llm, self.tools, prompt)
        self.agent_executor = AgentExecutor(
            agent=self.agent, 
            tools=self.tools, 
            verbose=True,
            handle_parsing_errors=True
        )

    async def run(self, input_message: str, context: ConversationState) -> str:
        """
        Run the master agent loop.
        """
        # Convert context history to LangChain messages
        chat_history = []
        for msg in context.conversation_history:
            if msg["role"] == "user":
                chat_history.append(HumanMessage(content=msg["content"]))
            elif msg["role"] == "agent":
                chat_history.append(AIMessage(content=msg["content"]))
        
        # Prepare context summary for system prompt
        context_summary = context.json()
        
        try:
            # We pass 'context' into the prompt via the system message format string
            # The prompt template expects 'context' variable in system message.
            # But we defined the system message in prompts.py with {context}.
            # LangChain's create_tool_calling_agent expects specific inputs.
            # We need to partial the prompt or pass it in invoke.
            
            # Use invoke to run the agent
            response = await self.agent_executor.ainvoke({
                "input": input_message,
                "chat_history": chat_history,
                "context": context_summary
            })
            
            return response["output"]
            
        except Exception as e:
            # Fallback error handling
            import traceback
            error_trace = traceback.format_exc()
            try:
                with open("backend_error.log", "w") as f:
                    f.write(f"Error: {e}\nTraceback:\n{error_trace}")
            except:
                pass
            print(f"Error in MasterAgent: {e}")
            return f"Sorry, I encountered an error: {str(e)}. Please try again."
