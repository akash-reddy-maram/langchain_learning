from langchain_openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv(override=True)
# print(os.getenv("OPENAI_API_KEY"))

llm = OpenAI(model = 'gpt-3.5-turbo-instruct')

result = llm.invoke("What is the Capital of Australia?")

print(result)