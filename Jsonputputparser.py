# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain_core.prompts import PromptTemplate,ChatPromptTemplate
# from langchain_core.output_parsers import JsonOutputParser
# import os
# load_dotenv()

# llm=ChatGroq(
#     api_key=os.environ.get("GROK_API_KEY"),
#     max_tokens=200,
#     max_retries=5,
#     model="openai/gpt-oss-120b",
#     temperature=0.8,
    
# )
# parser=JsonOutputParser()

# promt=PromptTemplate(template="Extract the imformation from giver data :{data}  {format_instructions}",input_variables=["data"],partial_variables={
#     "format_instructions":parser.get_format_instructions()
# })
# otput=llm.invoke(promt.invoke({"data":" my name is arpan gupta. i am a software enginner at tcs and having 2 year of experience"}))
# parse_output=parser.invoke(otput)
# print(parse_output)


from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
import os

load_dotenv()

llm = ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    model="openai/gpt-oss-120b",
    temperature=0
)

parser = JsonOutputParser()

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an information extractor.

{format_instructions}
"""
    ),
    (
        "human",
        "Extract details from:\n{text}"
    )
]).partial(
    format_instructions=parser.get_format_instructions()
)

chain = prompt | llm | parser

# result = chain.invoke({
#     "text": "My name is Arpan Gupta. I work at TCS as a Software Engineer with 2 years of experience."
# })
chain =prompt | llm | parser
print(chain.invoke({"text":"My name is Arpan Gupta. I work at TCS as a Software Engineer with 2 years of experience."}))