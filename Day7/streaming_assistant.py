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
    return client.chats.create(
        model=MODEL_NAME,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.5
        )
    )

def run_streaming_assistant():
    print("===Streaming AI Assistant(Real-Time + Memory)===")
    persona=clean_input(input("Choose AI persona (press Enter for default Python Tutor):" \
    ""))
    if not persona:
        persona="You are a helpful,concise Python and AI tutor."

    chat_session=create_chat_session(persona)
    chat_history=load_history(HISTORY_FILE)
    print("\n Ready! Type/clear to reset memory,/exit to quit.\n")

    while True:
        user_input=clean_input(input("You :"))
        if not user_input:
            continue

        command=user_input.lower()

        if command=="/exit":
            print("AI: Session Saved.Goodbye!")
            break
        elif command=="/clear":
            chat_history=[]
            save_history(HISTORY_FILE,chat_history)
            chat_session=create_chat_session(persona)
            print("AI : Memory and history cleared.\n")
            continue
        # Stream the response chunk by chunk 
        print("AI:",end=" ",flush=True)
        full_reply=""

        try:
            for chunk in chat_session.send_message_stream(user_input):
                if chunk.text:
                    print(chunk.text,end="",flush=True)
                full_reply+=chunk.text
                print("\n")#Move to a fresh line after streaming finishes 

        except Exception as e:
            full_reply=f"[API ERROR]{e}"
        print(f"\n{full_reply}\n")
        #Save the complete assesmbled reply to JSON
        chat_history.append(format_message("user",user_input))
        chat_history.append(format_message("assistant",full_reply.strip()))
        save_history(HISTORY_FILE,chat_history)

if __name__=="__main__":
    run_streaming_assistant()