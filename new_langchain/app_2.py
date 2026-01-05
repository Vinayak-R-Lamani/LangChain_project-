from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser 

import streamlit as st
import os
from dotenv import load_dotenv 
from pathlib import Path
load_dotenv(Path(__file__).resolve().parent / ".env")

os.environ["GOOGLE_GENAI_API_KEY"] = os.getenv("GEMENI_API_KEY")
os.environ["LANGSMITH_API_KEY"] = os.getenv("LANGSMITH_API_KEY") 
os.environ['LANGCHAIN_TRACE'] = 'true'


prompts = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Answer the question as concisely as possible."),
        ("user" , "Question:{question}"),
    ]
) 


st.title("Chat with Google Gemini LLM")
question = st.text_input("Enter your question:")

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    api_key = os.getenv("GEMENI_API_KEY"),
    temperature = 0.9
) 
output_parser = StrOutputParser() 

chain = prompts | llm | output_parser 
if question:
    st.write(chain.invoke({"question": question}))