from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")
response = model.invoke("Explain machine learning in simple language.")
print(response.content)

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b",temperature=1.7)
response = model.invoke("give me coffee shop name in one word.")
print(response.content)