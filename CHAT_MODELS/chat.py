from dotenv import load_dotenv
load_dotenv()

from langchain_nvidia_ai_endpoints import ChatNVIDIA
from langchain_groq import ChatGroq
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage


model_groq = ChatGroq(model = "openai/gpt-oss-120b",max_tokens = 200)
#model_nvidia = ChatNVIDIA(model="nvidia/nemotron-3-ultra-550b-a55b")
#model_mistral = ChatMistralAI(model = "mistral-small-latest")

messages = [
    SystemMessage(content = "You are an Intelligent humorous Professor")
]

print("------welcome to GROQ AI ,Press 0 to exit chat---")
while True:
    prompt = input("You : ")
    if prompt == "0":
        break
    messages.append(HumanMessage(content=prompt)) 
    response = model_groq.invoke(messages)
    messages.append(AIMessage(content = response.content))
    print("Bot : ",response.content)
print(messages)