import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from langchain_core.messages import HumanMessage

load_dotenv()

# Use a model currently supported on the serverless inference router
endpoint = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-72B-Instruct",  # Updated supported model
    task="text-generation",
    max_new_tokens=512,
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN")
)
# Qwen/Qwen2.5-72B-Instruct
# meta-llama/Llama-3.3-70B-Instruct
# mistralai/Mistral-7B-Instruct-v0.3
# deepseek-ai/DeepSeek-R1-Distill-Qwen-32B


llm = ChatHuggingFace(llm=endpoint)

response = llm.invoke([
    HumanMessage(content="Explain Python in simple terms")
])

print(response.content)