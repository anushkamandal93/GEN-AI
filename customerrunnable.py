from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import chain,RunnableLambda

template1 = ChatPromptTemplate.from_template("explain me this {topic}? Give ONLY the name in 2-3 words.")
model = init_chat_model("groq:openai/gpt-oss-20b")
parser = StrOutputParser()

@chain
def make_uppercase(text:str)->str:
    """A custom python function that turns AI output into uppercase"""
    return text.upper()

from langchain_core.runnables import RunnableLambda

def count_words(text :str) -> str:
    """ A Custom Python Function that counts words"""
    words = len(text.split())
    return f"{text}\n[Total Words : {words} ]"

word_counter_runnable = RunnableLambda(count_words)

chain = template1|model|parser|make_uppercase|word_counter_runnable
res=chain.invoke({"topic": "mobile phones"})
print(res)