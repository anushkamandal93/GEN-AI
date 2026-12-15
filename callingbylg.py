from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from rich import print

load_dotenv()

model = init_chat_model("openai/gpt-oss-20b",model_provider="groq")

systemprompt = "You are a helpful assistant."

response = model.invoke("Explain machine learning in simple language.")

print(response.content)