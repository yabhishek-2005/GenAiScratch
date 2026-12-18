from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

llm = HuggingFaceEndpoint(repo_id="deepseek-ai/DeepSeek-V4.1-Flash-1214")
model = ChatHuggingFace(llm=llm)
response = model.invoke("who are you bro ??")
print(response.content)