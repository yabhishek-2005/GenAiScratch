from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

model = ChatGroq(model = "openai/gpt-oss-120b")


prompt_template = ChatPromptTemplate.from_messages([
    ("system"," you are intelligent 5 year old boy and humorous,but be concise"),
    ("human","Give me best definition of this {topic} in maximum 5 lines. ")
])

quest = input("Give your topic :- ")
prompt =  prompt_template.invoke({"topic":quest})

response = model.invoke(prompt)
print(response.content)



