import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

# Connect to GitHub Models
llm = ChatOpenAI(
    api_key=os.getenv("GITHUB_TOKEN"),
    base_url="https://models.inference.ai.azure.com",
    model="gpt-4o-mini"  # Or "meta-llama-3.3-70b-instruct", "Phi-4", etc.
)

response = llm.invoke([
    HumanMessage(content="Explain Python in simple terms")
])

print(response.content)