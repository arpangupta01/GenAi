import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq

from langchain_core.prompts import AIMessagePromptTemplate, PromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate

tem=PromptTemplate(template="You are a helpful assistant that translates natural language into SQL queries. Translate the following natural language request into an SQL query: '{request}'",
input_variable=["request"],
partial_variables={"profession": "Software Engineer"},                   
                   )
llm =ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    model="openai/gpt-oss-120b",
    temperature=0.5,
    max_tokens=200,
    max_retries=2,
)
print(tem.invoke({"request": "List all users who signed up in the last 30 days."}))
response =llm.invoke(tem.invoke({"request": "List all users who signed up in the last 30 days."}))
print(response.content)

from langchain_core.prompts import ChatPromptTemplate
SystemMessagePromptTemplate=SystemMessagePromptTemplate.from_template("You are a helpful assistant that understand prohraming language. Translate the following natural language request into Python code: '{request}'")
HumanMessagePromptTemplate=HumanMessagePromptTemplate.from_template("{request}")

prompt=ChatPromptTemplate(messages=[SystemMessagePromptTemplate,HumanMessagePromptTemplate]
                   
                   )
response =llm.invoke(prompt.invoke({"request": "Write a python code to print 'Hello World'"}))
print(response.content)

