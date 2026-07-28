from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser,JsonOutputParser
import os
load_dotenv()



llm=ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    max_tokens=200,
    max_retries=5,
    model="openai/gpt-oss-120b",
    temperature=0.8,
    
)
parser=StrOutputParser()

promt=PromptTemplate(template="You are a helping assistant and a software engineer.Explain the topic {topic}",
                     input_variables=["topic"])
response=llm.invoke(promt.invoke({"topic":"decorator"}))
print(response)
with_parser=parser.invoke(response)
print(f" parse  {with_parser}")
