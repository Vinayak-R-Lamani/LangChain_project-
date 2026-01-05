from langchain_openai import ChatOpenAI 
from langchain_core.prompts import ChatPromptTemplate 
from langchain_core.output_parsers import StrOutputParser 
import streamlit as st 
import os 
from dotenv import load_dotenv  
from pathlib import Path 
load_dotenv(Path(__file__).resolve().parent / ".env")

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY") 
os.environ['LANGCHAIN_TRACE'] = 'true'

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Answer the question as concisely as possible."),
        ("user" , "Question:{question}"),
    ]
)


st.title("Chat with OpenAI LLM")
question = st.text_input("Enter your question:") 

llm = ChatOpenAI(
    model="gpt-5-nano",
) 

output_parser = StrOutputParser() 

chain = prompt | llm | output_parser

if question:
    st.write(chain.invoke({"question": question}))