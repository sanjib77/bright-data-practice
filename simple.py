from google import genai
from google.genai.types import HttpOptions
import os
from dotenv import load_dotenv
load_dotenv()

user_input = input("User: ")

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=user_input,
    
)
print(response.text)