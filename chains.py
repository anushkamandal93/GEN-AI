from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.llm import LLMChain
from langchain_classic.chains import SimpleSequentialChain

template1 = ChatPromptTemplate.from_template("What is a catchy company name for a business that makes {product}? Give ONLY the name in 2-3 words.")
model=init_chat_model("groq:openai/gpt-oss-20b") 
chain1=LLMChain(llm=model,prompt=template1)

template2 = ChatPromptTemplate.from_template("give me cool tag line for my company taht makes{product}.")
chain2=LLMChain(llm=model,prompt=template2)


main_chain=SimpleSequentialChain(chains=[chain1,chain2])
result=main_chain.run("chairs")
print(result)