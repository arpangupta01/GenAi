import langchain
print("LangChain version:", langchain.__version__)
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage
from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
import os

llm = ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    model="qwen/qwen3-32b",
    temperature=0,
    max_tokens=None,
    reasoning_format="parsed",
    timeout=None,
    max_retries=2,
    
)
# maxtoken tell model to stop generating after a certain number of tokens, None means no limit
# temperature controls randomness, 0 means deterministic output and 1 means more random output is you have to do some mathematic calculation then use temperature 0.5 or 0.7 for more randomness
# resoning_format="parsed" means the model will return a structured output that can be easily parsed and used in your application. This is useful for tasks like generating SQL queries, where you want to extract specific information from the model's response.
# max_retries=2 means the model will retry the request up to 2 times if it fails. This is useful for handling transient errors or network issues.

messages=[(
    "system", "You are a helpful assistant that translates natural language into SQL queries.",
    
),("human", "Translate the following natural language request into an SQL query: 'List all users who signed up in the last 30 days.'")]
response=llm.invoke(messages)
print(response.content)


