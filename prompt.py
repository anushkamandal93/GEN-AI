from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from rich import print
model = init_chat_model(model="openai/gpt-oss-20b", model_provider="groq")
state=input("Enter your question: ")
response = model.invoke(f"capital of {state} is?") #prompt template
print(response.content)

from langchain_core.prompts import ChatPromptTemplate, PromptTemplate 
template = PromptTemplate.from_template("What is the capital of {state}?")
prompt = template.invoke({"state": state})
res=model.invoke(prompt)
print(res.content)

from langchain_core.prompts import ChatPromptTemplate
template = ChatPromptTemplate.from_messages ([
    ("system","answer in one word.")
    ("human","what is the capital of {state}?"),
])
prompt = template.invoke({"state":"punjab"})
res = model.invoke(prompt)
print(res.content)