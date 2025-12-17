from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime
import uuid

from backend.app.database.schemas import ChatMessageRequest, ChatMessageResponse, CustomerCreate
from backend.app.agents.conversation_state import ConversationState
from backend.app.agents.master_agent import MasterAgent

# In-memory storage for session state (Use Redis in production)
session_storage = {}

router = APIRouter()

@router.post("/start")
async def start_chat_session(customer_data: CustomerCreate):
    """Start a new chat session"""
    session_id = str(uuid.uuid4())
    
    # Initialize State
    state = ConversationState(
        customer_name=customer_data.name,
        pan_number=customer_data.pan,
        aadhar_number=customer_data.aadhar_last_4
    )
    session_storage[session_id] = state
    
    # Ideally save customer to DB here
    
    return {
        "session_id": session_id,
        "message": f"Hi {customer_data.name}! Welcome to Fin.AI. I can help you get a personal loan up to ₹25 Lakhs in just 90 seconds. How much loan amount are you looking for?",
        "timestamp": datetime.utcnow().isoformat()
    }

@router.post("/message")
async def send_chat_message(request: ChatMessageRequest):
    """Process message via Master Agent"""
    if request.session_id not in session_storage:
        raise HTTPException(status_code=404, detail="Session not found")
    
    state = session_storage[request.session_id]
    
    # Update History
    state.add_message("user", request.message)
    
    # Run Agent
    start_time = datetime.now()
    agent = MasterAgent()
    response_text = await agent.run(request.message, state)
    end_time = datetime.now()
    
    state.add_message("agent", response_text)
    
    return ChatMessageResponse(
        session_id=request.session_id,
        agent_response=response_text,
        application_status=state.current_step,
        processing_time_ms=int((end_time - start_time).total_seconds() * 1000)
    )
