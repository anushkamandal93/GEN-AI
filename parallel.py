from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough, chain,RunnableParallel


model = init_chat_model("groq:openai/gpt-oss-20b")
parser = StrOutputParser()

template1 = ChatPromptTemplate.from_template("explain this {topic}?")
chain1 = template1 | model | parser

template2 = ChatPromptTemplate.from_template("explain this {topic}?")
chain2 = template2 | model | parser


parallel_chain = RunnableParallel(
    {
        "simple_explanation" : chain1,
        "expert_explanation" : chain2,
        "orignal_topic" : RunnablePassthrough()
    }
)

result = parallel_chain.invoke({"topic": "cloud computing"})
print(result["orignal_topic"])
print("-----------------------------")
print(result["simple_explanation"])
print(result["expert_explanation"])

