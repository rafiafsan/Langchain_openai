from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini",temperature=0.7,api_key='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')

result = llm.invoke('What is the capital of Bangladesh')

print(result.content)