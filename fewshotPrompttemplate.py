import os
from dotenv import load_dotenv
load_dotenv()
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate,FewShotPromptTemplate

llm =ChatGroq(
    api_key=os.environ.get("GROK_API_KEY"),
    max_tokens=200,
    max_retries=2,
    model="openai/gpt-oss-120b",
    temperature=0.5,
    )

examples = [

    {
        "question":"2+2",
        "answer":"4"
    },

    {
        "question":"5+5",
        "answer":"10"
    }

]
example_prompt=PromptTemplate(
    input_variables=["question","answer"],
    template="Question: {question}\nAnswer: {answer}"
)
few_shot_prompt=FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    prefix="You are a helpful assistant that can answer simple math questions.",
    suffix="Question: {input}\nAnswer:",
    input_variables=["input"],
)
pm=few_shot_prompt.invoke({"input":"10*10"})
response=llm.invoke(pm)
print(response.content)
