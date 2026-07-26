import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# 1. Safely load the .env file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path)

# 2. Check if the key loaded correctly (This will print True if it worked, False if it failed)
print(f"Did the API key load? {'OPENAI_API_KEY' in os.environ}")

# 3. Initialize the model
# (If LLM_MODEL is missing from .env, it defaults to gpt-4o-mini)
llm = ChatOpenAI(
    model_name=os.getenv("LLM_MODEL", "gpt-4o-mini")
)

# 4. Run the prompt
response = llm.invoke([
    HumanMessage(content="Explain Python in simple terms")
])

print(response.content)