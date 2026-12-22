command=""
if command=="/exit":
    print("closing session...")
elif command =="/help":
    print("commands:/help,/clear,/stats,/exit")
elif command=="/clear":
    print("chat history clear")
else:
    print("Sending prompt to Ai")