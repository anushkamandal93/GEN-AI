""" from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from rich import print
model = init_chat_model(model="openai/gpt-oss-20b", model_provider="groq")
#model 2 = gemine
response = model.invoke("capital of France?")
str_parser = StrOutputParser()
parsed_output = str_parser.parse(response)
print(parsed_output)

#** Marks in the o/p means its a placeholder.  """

""" from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import CommaSeparatedListOutputParser, StrOutputParser
from rich import print
model = init_chat_model(model="openai/gpt-oss-20b", model_provider="groq")
commaparser= CommaSeparatedListOutputParser()
response = model.invoke(f"list 5 fruits+{commaparser.get_format_instructions()}")
ans=commaparser.invoke(response)
print(ans) """

""" from dotenv import load_dotenv
load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import CommaSeparatedListOutputParser, StrOutputParser,JsonOutputParser
from rich import print
model = init_chat_model(model="openai/gpt-oss-20b", model_provider="groq")
jasonparser=JsonOutputParser()
response = model.invoke(f"list 5 fruits+{jasonparser.get_format_instructions()}")
ans=jasonparser.invoke(response)
print(ans) 

#problem with json parser is that it will give error if the output is not in json format. 
#so we have to use try except block to handle the error.
 """

