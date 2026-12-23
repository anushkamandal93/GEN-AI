from dotenv import load_dotenv
load_dotenv()   
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from rich import print, prompt

template1= ChatPromptTemplate.from_template("What is a catchy company name for a business that makes {product}? Give ONLY the name in 2-3 words.")
model = init_chat_model("groq:openai/gpt-oss-20b")
parser = StrOutputParser()
Chain1= template1 | model | parser
res = Chain1.invoke({"product": "chairs"})
print(res)


template2= ChatPromptTemplate.from_template("give me cool tag line for my company that makes {company_name} that makes {product}.")
Chain2 = template2 | model | parser 
chain = ({"company_name": Chain1, "product": "chairs"} | Chain2)
res=chain.invoke({"product": "chairs"})
print(res)

chain = prompt | model | parser
res = chain.invoke({"state":"Gujarat"})
print(res)
states_list = [
    {"state": "Gujarat"},
    {"state": "Kerala"},
    {"state": "Rajasthan"}
]

chain = prompt | model | parser
batch_result = chain.batch(states_list)

for item in batch_result:
    print(item)


#METHOD 3:- STREAM (for chatbot)

chain = prompt | model | parser
for chunk in chain.stream({"state":"Maharashtra"}):
    print(chunk,end="Learning does not end when a student walks across a graduation stage. In a world shaped by rapid technological change and evolving careers, lifelong learning has become essential for personal growth and adaptability. Choosing to keep learning keeps the mind sharp, builds confidence, and opens doors to new opportunities at every stage of life.")
"First, continuous learning helps people adapt to a changing world. New tools, skills, and ideas emerge every year across almost every profession. Someone who stops studying after formal schooling risks falling behind. By taking short courses, reading books, or learning digital skills, individuals stay relevant and resilient when industries shift. Adaptability turns uncertainty into a chance to grow rather than a reason to worry."
""" Second, learning enriches daily life beyond work and grades. Curiosity drives people to explore history, languages, art, science, or practical hobbies like cooking and gardening. Each new skill adds depth to how we see the world and connects us with others who share similar interests. A person who stays curious often finds greater joy in ordinary moments because they notice details others miss.
Third, lifelong learning strengthens mental well-being and self-belief. Mastering something difficult—even a small skill—proves that growth is always possible. That sense of progress builds self-esteem and healthy habits of focus. Research in cognitive health also suggests that mentally engaging activities help keep the brain active as people age.
At the same time, lifelong learning requires consistency rather than perfection. Busy schedules, fatigue, and self-doubt often get in the way. The best approach is to start small. Reading for fifteen minutes a day, listening to an educational podcast on a commute, or practicing a skill a few times a week adds up over time. Treating mistakes as part of the process makes learning sustainable instead of stressful.
Ultimately, lifelong learning is an investment in who we become. It keeps us humble enough to ask questions and bold enough to try new things. Whether pursued for a career change, a personal passion, or simple curiosity, ongoing learning empowers us to navigate life with purpose and clarity. """ 

