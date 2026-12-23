print("=== AI CLI Assistant (type /help for commands,/exit to quit)===\n")
message_count=0
while True:
    raw_input =input("You:")
    cleaned=raw_input.strip()

    # Skip empty inputs without counting them 
    if not cleaned:
        continue
    command=cleaned.lower()
    # Route slash commands
    if command=="/exit":
        print(f"Bot: Session ended after {message_count}messages.Goodbye!")
        break
      
    elif command == "/help":
        print("Bot:Commans->/help,/clear,/stats,/exit")
    elif command=="/clear":
        message_count=0
        print("Bot:[Session counter reset]")
    elif command =="/stats":
        print(f"Bot: You have sent {message_count}messages this session.")
    
    
    
    else:
        message_count +=1
        # Basic keywords routing (placeholder before Day 5 LLM API)
        if "python" in command:
            print("Bot: Python is the #1 Language for AI engineering.")
        elif "hello" in command or "hi" in command:
            print ("Bot: Hello! Ask me a question or type /help. ")
        else:
            print (f"Bot: Received '{cleaned}'.(Live LLM coming on Day 5!)")


        