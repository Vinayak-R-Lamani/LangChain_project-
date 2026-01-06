from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

st.title("LangChain Local LLM Client")

question = st.text_input("Enter your question:")

prompts = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Answer the question as concisely as possible."),
    ("user", "Question: {question}")
])

llm = ChatOpenAI(model="gpt-5-nano")

chain = prompts | llm | StrOutputParser()

if question:
    with st.spinner("Thinking..."):
        response = chain.invoke({"question": question})
        st.success("LLM called")
        st.write(response)
