from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st 
import os 
from dotenv import load_dotenv 

load_dotenv()

os.environ['GOOGLE_API_KEY'] = os.getenv('GEMENI_API_KEY')
os.environ['LANGSMITH_API_KEY'] = os.getenv('LANGSMITH_API_KEY')
os.environ['LANGCHAIN_PROJECT'] = os.getenv('LANGCHAIN_PROJECT')
os.environ['LANGCHAIN_TRACE'] = 'true'

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant.Provide detailed and informative answers to user queries."),
        ("user","Question:{question}")
    ]
)

st.title("Chat with Gemini")
input_text = st.text_input("Ask something:")

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    api_key = os.getenv("GEMENI_API_KEY"),
    temperature = 0.3
)
output = StrOutputParser()

chain = prompt | llm | output 

if input_text:
    st.write(chain.invoke({"question":input_text}))