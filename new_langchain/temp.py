from openai import OpenAI 

from dotenv import load_dotenv 

load_dotenv() 


import os 

os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY') 


client  = OpenAI()
response = client.responses.create(
    model="gpt-5-nano",
    input="richest person in the world just give person name ?",

) 
print(response.output_text)