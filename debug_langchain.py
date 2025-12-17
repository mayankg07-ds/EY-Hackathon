try:
    from langchain.agents import AgentExecutor
    print("AgentExecutor found in langchain.agents")
except ImportError as e:
    print(f"Error 1: {e}")

try:
    from langchain.agents.agent import AgentExecutor
    print("AgentExecutor found in langchain.agents.agent")
except ImportError as e:
    print(f"Error 2: {e}")

try:
    import langchain
    print(f"LangChain version: {langchain.__version__}")
    print(f"LangChain location: {langchain.__file__}")
except Exception as e:
    print(f"Error 3: {e}")
