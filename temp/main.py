from fastapi import FastAPI 
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langserve import add_routes 
import uvicorn 
import os
from dotenv import load_dotenv 


load_dotenv() 

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")  

print('server started')

app = FastAPI(
    title = "LangServe LLM API Server",
    version = "1.0.0",
    description = "An API server to serve LLMs using LangServe and LangChain"
) 

add_routes(
    app,
    ChatOpenAI(),
    path = "/openai"
) 

model  = ChatOpenAI(
    model="gpt-5-nano",
) 

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    api_key = os.getenv("GEMENI_API_KEY"),
) 

prompt1 = ChatPromptTemplate.from_template("Write Points about this {topic} in 5 points each point must contain 7")
prompt2 = ChatPromptTemplate.from_template("Write Poew about this {topic} which contain 15 word")

add_routes(
    app,
    prompt1|llm,
    path = "/openai/points"
    
)
add_routes(
    app,
    prompt2|model,
    path = "/genai/poem"
     
)


if __name__ == "__main__":
    uvicorn.run(app, host = "localhost" , port =8000)