# from dotenv import load_dotenv
# from langchain_core.runnables import RunnableSequence
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import JsonOutputParser
# import os

# load_dotenv()

# llm = ChatGroq(
#     api_key=os.environ.get("GROK_API_KEY"),
#     model="openai/gpt-oss-120b",
#     temperature=0
# )

# parser = JsonOutputParser()

# prompt = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         """
# You are an information extractor.

# {format_instructions}
# """
#     ),
#     (
#         "human",
#         "Extract details from:\n{text}"
#     )
# ]).partial(
#     format_instructions=parser.get_format_instructions()
# )


# run_sequence=RunnableSequence(prompt)

# print(run_sequence.invoke({"text":"My name is Arpan Gupta. I work at TCS as a Software Engineer with 2 years of experience."}))

# from dotenv import load_dotenv
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import JsonOutputParser
# from langchain_core.runnables import RunnableLambda
# import os

# load_dotenv()

# llm = ChatGroq(
#     api_key=os.environ.get("GROK_API_KEY"),
#     model="openai/gpt-oss-120b",
#     temperature=0
# )

# parser = JsonOutputParser()

# prompt = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         """
# You are an information extractor.

# {format_instructions}
# """
#     ),
#     (
#         "human",
#         "Extract details from:\n{text}"
#     )
# ]).partial(
#     format_instructions=parser.get_format_instructions()
# )


# # RunnableLambda function
# def capitalize_fields(data):
#     for field in ["name", "profession", "company"]:
#         if field in data:
#             data[field] = data[field].upper()
#     return data


# uppercase = RunnableLambda(capitalize_fields)

# chain = prompt | llm | parser | uppercase

# result = chain.invoke({
#     "text": "My name is Arpan Gupta. I work at TCS as a Software Engineer with 2 years of experience."
# })

# print(result)

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.runnables import RunnablePassthrough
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
        "Extract information from:\n{text}"
    )
]).partial(
    format_instructions=parser.get_format_instructions()
)

# Create extraction chain
extract_chain = prompt | llm | parser

# Use RunnablePassthrough
chain = RunnablePassthrough.assign(
    extracted=extract_chain
)

result = chain.invoke({
    "text": "My name is Arpan Gupta. I work at TCS as a Software Engineer with 2 years of experience."
})

print(result)