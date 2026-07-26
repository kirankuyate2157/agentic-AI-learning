import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

# OpenRouter uses OpenAI-compatible format
llm = ChatOpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    model="openrouter/free"  # Auto-routes to the best available free model
)

response = llm.invoke([
    HumanMessage(content="Explain Python in simple terms")
])

print(response.content)