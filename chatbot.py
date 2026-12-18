""" from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model

from rich import print

model = init_chat_model(model="openai/gpt-oss-20b", model_provider="groq")
history = []
while True:
    prompt = input("human:(enter exit to stop) ")
    history.append(("human", prompt))
    if prompt == "exit":
        break
    response = model.invoke(history)
    history.append(("ai", response.content))
    print(f"ai: {response.content}")
print(history) #tuples not dict cuz dict is unique """


""" from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage , AIMessage ,SystemMessage
model = init_chat_model("groq:openai/gpt-oss-20b")
history = [SystemMessage(content="you are funnychatbot you have to answer in funny way beacuse user is child")]
while True:
    prompt = input("human :(enter exit to stop)")
    history.append(HumanMessage(content=prompt))
    if prompt =="exit":
        break
    res = model.invoke(history)
    history.append(AIMessage(content=res.content))
    print(f"ai : {res.content}")   
print(history)    """    
#we make history as list of messages because we can have multiple messages from human and ai and we can keep track of the conversation.
#we make history cuz llm has no memory so we have to keep track of the conversation and pass it to the model every time we invoke it.
 
from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
from langchain.chat_models import init_chat_model

model = init_chat_model("groq:openai/gpt-oss-20b", temperature=0.7)

# 1. Define Template with placeholder in the middle
template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful and concise AI tutor."),
    ("placeholder", "{chat_history}"),  # Dynamic message list slot
    ("human", "{question}")             # Current user question
])

# 2. History Storage
chat_history = []

print("welcome to chatbot - Type 'exit' to quit")

while True:
    user_query = input("You: ")
    if user_query.lower() == "exit":
        break

    # Step A: Format template with history and current question
    formatted_prompt = template.invoke({
        "chat_history": chat_history,
        "question": user_query
    })

    # Step B: Call the model
    response = model.invoke(formatted_prompt)

    print("AI:", response.content)
    print()

    # Step C: Update history for the next iteration
    chat_history.append(HumanMessage(content=user_query))
    chat_history.append(AIMessage(content=response.content))

         