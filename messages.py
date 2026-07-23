from langchain.messages import HumanMessage, SystemMessage, AIMessage
from langchain_groq import ChatGroq 
from dotenv import load_dotenv
load_dotenv()
import os

messages=[
    SystemMessage(content="You are a helpful assistant that translates natural language into SQL queries."),
    HumanMessage(content="Translate the following natural language request into an SQL query: 'List all users who signed up in the last 30 days.'")
    
]
llm=ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    temperature=0.5,
    max_tokens=200,
    model="openai/gpt-oss-120b",
    
) 

prompt=input("You can enter your prompt here: ")
messages.append(HumanMessage(content=prompt))
response=llm.invoke(messages)
messages.append(AIMessage(content=response.content))
print(messages[-1].content)

