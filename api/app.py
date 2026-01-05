from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langserve import add_routes
import uvicorn
import os 
from dotenv import load_dotenv 
load_dotenv() 

os.environ['GOOGLE_API_KEY'] = os.getenv('GEMENI_API_KEY')

app = FastAPI(
    title = "Chat with Gemini API",
    version = "1.0.0",
    description = "An API to chat with Google Gemini model using LangChain and FastAPI"
)

prompts = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant.Provide detailed and informative answers to user queries."),
        ("user","Question:{question}")
    ]
)

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash", 
    temperature = 0.3,
)

chain = prompts |llm

add_routes(
    app,
    ChatGoogleGenerativeAI(),
    path = "/chat-gemini",
)