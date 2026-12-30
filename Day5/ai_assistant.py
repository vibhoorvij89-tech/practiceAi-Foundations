import os 
from dotenv import load_dotenv
from google import genai
from Day6.chat_utils import clean_input,format_message,load_history,save_history

# 1. Load environment variables
load_dotenv()
API_KEY=os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found. Check your .env file!")

# 2. Initialize the gemini client
client=genai.Client(api_key=API_KEY)
MODEL_NAME="gemini-3.5-flash"

HISTORY_FILE="chat_history.json"

def show_history(history):
    """Displays saved conversation turns."""
    if not history:
        print("AI:No messages recorded yet.")
        return
    for msg in history:
        role=msg.get("role","unknown").capitalize()
        content=msg.get("content","")

def ask_llm(prompt):
    """Sends a prompt to the LLM and returns the reply text safely."""
    try:
        response=client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        )
        return response.text.strip()
    except Exception as e :
        return f"[API Error]Could not get a response:{e}"

def run_assistant():
    chat_history=load_history(HISTORY_FILE)
    print(f"Loaded{len(chat_history)}previous messages.")
    print("===Live Terminal AI Assistant(/history,/clear,/exit)===\n")

    while True:
        user_input=clean_input(input("You: "))
        if not user_input:
            continue

        command=user_input.lower()

        if command=="/exit":
            print("AI : Conversation saved. Goodbye!")
            break
        elif command=="/history":
            show_history(chat_history)
            continue
        elif command=="/clear":
            chat_history=[]
            save_history(HISTORY_FILE,chat_history)

            print("AI: History cleared.")
            continue

    # Send to live LLM
        print("AI: Thinking...")
        ai_reply=ask_llm(user_input)
        print(f"AI: {ai_reply}\n")

    # Save both turns to JSON
        chat_history.append(format_message("user",user_input))
        chat_history.append(format_message("assistant",ai_reply))
        save_history(HISTORY_FILE,chat_history)

if __name__=="__main__":
    run_assistant()


