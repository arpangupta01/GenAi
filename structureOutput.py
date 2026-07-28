from pydantic import BaseModel , Field
from typing import List, Optional
import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from typing_extensions import TypeDict


class response(BaseModel):
    name: str=Field(description="Name of the person")
    age:int=Field(description="Age of the person")
    city:str=Field(description="City of the person")
    

llm=ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    temperature=0.5,
    max_tokens=200,
    model="openai/gpt-oss-120b",
) 

str_llm=llm.with_structured_output(response)
prompt=PromptTemplate(template="You are a helpful assistant that extracts structured information from natural language. Extract the name, age, and city of the person from the following text: 'John is 30 years old and lives in New York.'")

response=str_llm.invoke(prompt.invoke({}))
print(response)