from groq import Groq
from rich import print
from dotenv import load_dotenv

load_dotenv()
import os
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

res = client.chat.completions.create(
    model="openai/gpt-oss-20b", 
    messages=[
        {"role": "user", 
         "content": "What is the capital of France?"}
    ],
)
print(res.choices[0].message)