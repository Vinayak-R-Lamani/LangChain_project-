from google import genai 
from dotenv import load_dotenv
from langchain_community.llms import Goo
import os
load_dotenv()

api_key = os.getenv("GEMENI_API_KEY")
print("API KEY FOUND:", bool(api_key))  # debug line

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="what is weather report in Bengaluru today?",
)

print(response.text)