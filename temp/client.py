import requests
import streamlit as st 

def get_openai_response(input_text):
    response = requests.post(
        "http://localhost:8000/openai/points/invoke",
        json = {'input' : {"topic" : input_text}}
    )
    return response.json()["output"]['content'] 

def get_gemini_response(input_text):
    response = requests.post(
        "http://localhost:8000/genai/poem/invoke",
        json = {'input' : {"topic" : input_text}}
    )
    return response.json()["output"]['content']  



st.title("LangServe LLM API Client")
input_text = st.text_input("Write an essay on :")
input_summary = st.text_input("Summarize the following text :") 


if input_text:
    with st.spinner("Thinking.."):
        openai_response = get_openai_response(input_text)
        st.subheader("OpenAI GPT-5-Nano Response:")
        st.write(openai_response) 
    
if input_summary:
    with st.spinner("Thinking.."):
        gemini_response = get_gemini_response(input_summary)
        st.subheader("Gemini-2.5-Flash Summary:")
        st.write(gemini_response) 