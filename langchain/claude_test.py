import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

load_dotenv()

# Connect to GitHub Models (Free access to Claude)
llm = ChatOpenAI(
    api_key=os.getenv("GITHUB_TOKEN"),
    base_url="https://models.inference.ai.azure.com",
    model="claude-3-5-sonnet"
)

response = llm.invoke([
    HumanMessage(content="Explain quantum computing in simple terms.")
])

print(response.content)

# import os
# from dotenv import load_dotenv
# from langchain_anthropic import ChatAnthropic
# from langchain_core.messages import HumanMessage

# load_dotenv()

# # Initialize Claude (Sonnet, Haiku, or Opus)
# llm = ChatAnthropic(
#     model="claude-3-5-sonnet-20241022",
#     temperature=0,
#     max_tokens=1024,
# )

# response = llm.invoke([
#     HumanMessage(content="Explain quantum computing in simple terms.")
# ])

# print(response.content)