import asyncio
from backend.app.agents.master_agent import MasterAgent
from backend.app.agents.conversation_state import ConversationState

async def test_agent():
    print("Initializing Agent...")
    try:
        agent = MasterAgent()
        print("Agent Initialized.")
        
        state = ConversationState(
            customer_name="Test User",
            pan_number="ABCDE1234F",
            aadhar_number="1234"
        )
        state.add_message("user", "I need a loan")
        
        print("Running Agent...")
        response = await agent.run("I need a loan", state)
        print(f"Response: {response}")
        
    except Exception as e:
        import traceback
        traceback.print_exc()
        print(f"Test Failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_agent())
