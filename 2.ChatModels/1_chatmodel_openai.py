from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

model = ChatOpenAI(model='gpt-4', temperature=0, max_completion_tokens=3)

result = model.invoke("What is the capital of USA?")

print(result)