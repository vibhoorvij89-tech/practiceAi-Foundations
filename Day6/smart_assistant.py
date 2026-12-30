import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from chat_utils import clean_input,format_message,load_history,save_history

load_dotenv()
API_KEY=os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file!")

client=genai.Client(api_key=API_KEY)
MODEL_NAME="gemini-3.5-flash"
HISTORY_FILE="chat_history.json"

def create_chat_session(system_prompt):
    """starts a new mutli-turn Gemini chat session with a system instruction."""
    return client.chats.create(
        model=MODEL_NAME,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.5
        )
    )
def run_smart_assistant():
    print("=== Smart AI Assistant(Multi- turn Memory)===")
    persona=clean_input(input("Choose AI persona(press Enter for default Python Tutor):"
    ))
    if not persona:
        persona="You are a helpful,concise Python and AI tutor."

    chat_session=create_chat_session(persona)
    chat_history=load_history(HISTORY_FILE)
    print(f"\n Persona active! Type/clear to reset memory,/exit to quit.\n")

    while True:
        user_input=clean_input(input("You: "))
        if not user_input:
            continue

        command=user_input.lower()

        if command=="/exit":
            print("AI: Session saved.Goodbye!")
            break
        elif command=="/clear":
            chat_history=[]
            save_history(HISTORY_FILE,chat_history)
            chat_session=create_chat_session(persona)#Reset live LLM memry
            print("AI: Memory and history cleared.\n")
            continue

        try:
            print("AI: Thinking..")
            response=chat_session.send_message(user_input)
            ai_reply=response.text.strip()
        except Exception as e :
            ai_reply=f"[API ERROR]{e}"

        print(f"AI:{ai_reply}\n")

        chat_history.append(format_message("user",user_input))
        chat_history.append(format_message("assistant",ai_reply))
        save_history(HISTORY_FILE,chat_history)
if __name__=="__main__":
    run_smart_assistant()

