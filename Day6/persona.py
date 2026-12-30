# persona
import os 
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME="gemini-3.5-flash"

prompt="Give me 3 creative startup names for an AI- powexiered study app."

for temp in [0.1,1.2]:
    print(f"\n--Temprature:{temp}--")
    response=client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction="Be breif. Returns only a numbered list",
            temperature=temp
        )
    )
    print(response.text.strip())