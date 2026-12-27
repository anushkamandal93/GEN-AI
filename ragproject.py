from dotenv import load_dotenv
load_dotenv()
import os
from langchain.chat_models import init_chat_model 
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.output_parsers import StrOutputParser


embeddingModel= HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

vector = embeddingModel.embed_documents(["hello world","my name is anushka"])
print(vector)
print(len(vector))


""" pdfloader=PyPDFLoader("data/iitd 30.pdf")
docs=pdfloader.load()
splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
doc_chunks=splitter.split_documents(docs)

collection_name="my_db"
DB_DIR='./chroma_db'
vector_store=Chroma(collection_name=collection_name,
                    embeddingModel=embeddingModel,
                    persist_directory=DB_DIR,
                    document=doc_chunks
                )
user_question = "what is the main topic of this document"

usefull_data = vector_store.similarity_search(user_question, k=3)
context_text = "\n\n".join([doc.page_content for doc in usefull_data])

rag_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer the user's question ONLY based on the provided context. If the answer cannot be found in the context, say 'I cannot find the answer in the provided documents.'"),
    ("human", "Context:\n{context}\n\nQuestion: {question}")
])

model = init_chat_model("groq:openai/gpt-oss-20b") 

rag_chain = rag_prompt | model | StrOutputParser()

response = rag_chain.invoke({"context":context_text , "question":user_question})

print(response)"""

DB_DIR = "./chroma_db_hf"
COLLECTION_NAME = "rag_knowledge"

# print(f"Step 1: Loaded {len(docs)} pages from PDF.")
# print(f"Step 2: Created {len(doc_chunks)} chunks.")


"""Embedding model: runs on your computer, no key, no limit. Vector of 384 numbers"""
embeddingModel = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

"""First run: load -> split -> embed -> store in Chroma (saved in ./chroma_db). Next runs: open the saved DB"""
if not os.path.exists(DB_DIR):
    loader = PyPDFLoader("data/iitd 90.pdf")
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=50)
    doc_chunks = splitter.split_documents(docs)
    
    vector_store = Chroma.from_documents(documents=doc_chunks,
                                     embedding=embeddingModel,
                                     persist_directory=DB_DIR,
                                     collection_name=COLLECTION_NAME
                                     )
else:
     vector_store = Chroma(
        persist_directory=DB_DIR,
        embedding_function=embeddingModel,
        collection_name=COLLECTION_NAME
     )
    
user_question = "what cgpa is needed to apply for branch change"

"""Retrieve: find the 3 chunks closest in meaning to the question"""
retrieved_docs= vector_store.similarity_search(query=user_question,k=3)
context_text = "\n\n".join([doc.page_content for doc in retrieved_docs])

"""Augment + Generate: put the chunks in the prompt, the LLM answers from them"""
rag_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Answer the user's question ONLY based on the provided context. If the answer cannot be found in the context, say 'I cannot find the answer in the provided documents.'"),
    ("human", "Context:\n{context}\n\nQuestion: {question}")
])

model = init_chat_model("groq:openai/gpt-oss-20b")

rag_chain = rag_prompt | model | StrOutputParser()
response = rag_chain.invoke({"context":context_text , "question":user_question})
                                            
print(response)


