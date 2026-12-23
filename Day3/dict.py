message={
    "role":"user",
    "content":"Explain Python lists in one sentence."
}
print(message["role"])          #Output:user
print(message.get("tokens",0))  #Safe lookup:returns 0 if "tokens " doesnt exist
message["tokens"]=12            #Adds a new key value pair
print(message.get("tokens"))