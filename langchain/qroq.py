import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

load_dotenv()

# Free, lightning-fast Llama model via Groq
llm = ChatGroq(model_name="llama-3.3-70b-versatile")

response = llm.invoke([
    HumanMessage(content="Explain Python in simple terms")
])

print(response.content)