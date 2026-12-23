print("=== AI Prompt Validator===\n")

raw_prompt= input("Enter your prompt:-")
#1 clean extra whitespace and normalize casing for checks 
cleaned=raw_prompt.strip()
normalized=cleaned.lower()
# 2 Validate before processing
if not cleaned:
    print("Error: Prompt cannot be empty.")
elif len(cleaned)<5:
    print("Error : Prompt is too short. Please provide more details.")
elif "password" in normalized or "api_key" in normalized:
    print("warning: Do not share sensitive credentials in prompts.")
else:
    print("\n Prompt accepted!")
    print(f"cleaned Prompt: {cleaned}")
    print(f"cleaned Prompt: {len(cleaned)}")
# Add a check that warns the user if the prompt exceeds 200 characters.