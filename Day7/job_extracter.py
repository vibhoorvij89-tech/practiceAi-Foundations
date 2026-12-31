import json
import os
from dotenv import load_dotenv
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL_NAME="gemini-3.8-flash"

# 1. Define the output schema
class jobDetails(BaseModel):
    job_title: str
    company: str
    location: str
    required_skills: list[str]
    experience_years: int
    is_remote: bool
    salary_range: str

def extract_job_info(raw_text):
    """Extracts structured job data from unstructured text."""
    try:
        response=client.models.generate_content(
            model=MODEL_NAME,
            contents=f"Extract the job details from this posting:\n\n{raw_text}",
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=jobDetails,
                temperature=0.1
            )
        )
        return json.loads(response.text)
    except  Exception as e:
        print(f"[Error]Extratcion failed:{e}")
        return None

if __name__=="__main__":
    sample_post="""
    We are hiring a junior AI Engineer at NovaTech Labs!
    This is a fully remote role based out of Bengaluru.
    You need at least  year of experience with Python,Git,REST APIs,and LLMs.
    if salary info is missing then return not specified 'NOT SPECIFIED'
    """

    print("===Extracting Structured Job Data===\n")
    job_data=extract_job_info(sample_post)

    if job_data:
        print(json.dumps(job_data,indent=2))
        with open ("extracted_job.json","w") as f:
            json.dump(job_data,f,indent=2)
        print("\n Saved to extracted_job.json!")