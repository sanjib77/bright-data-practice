from google import genai
from google.genai.types import HttpOptions
import os
from dotenv import load_dotenv

load_dotenv()

# Short system prompt to enforce brevity and reduce tokens
SYSTEM_PROMPT = (
    "You are a concise assistant. Reply in short sentences and be as brief as possible. "
    "Limit your response to about 80 tokens unless the user asks for more."
)

user_input = input("User: ")

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Combine system prompt with the user input so the model sees the brevity instruction.
# Also cap the model's output tokens to keep responses short and reduce cost.
combined_input = SYSTEM_PROMPT + "\n\n" + user_input

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=combined_input,
)

print(response.text)