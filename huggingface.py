from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
import os
from dotenv import load_dotenv
from huggingface_hub import login

load_dotenv()

token = os.getenv("HUGGINGFACE_API_KEY") or os.getenv("HUGGINGFACEHUB_API_TOKEN")
if not token:
    raise RuntimeError("HUGGINGFACE_API_KEY is not set. Add it to your .env file or environment.")

# login(token=token)
model = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V4-Flash",
    task="text-generation",
    max_new_tokens=512,
    do_sample=False,
    repetition_penalty=1.03,
    huggingfacehub_api_token=token,
)

chat = ChatHuggingFace(llm=model, verbose=True)
messages = [
    ("system", "You are a helpful translator. Translate the usersentence to French."),
    ("human", "I love programming."),
]
response = chat.invoke(messages)
print(response.content)