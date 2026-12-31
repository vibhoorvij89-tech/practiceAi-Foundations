import os 
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. Define the exact JSON strucutre you want back
class Booksummary(BaseModel):
    title:str
    author:str
    key_takeaways: list[str]
    difficulty_level: str

# 2. Request sturctured Json from gemini
response=client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Summarize the book 'Atomic Habits'. ",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Booksummary
    )
)
# 3. Print the raw json string
print(response.text)