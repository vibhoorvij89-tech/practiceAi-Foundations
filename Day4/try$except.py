try:
    max_tokens=int(input("Enter max number of tokens:"))
    print(f"Tokens limit set to:-{max_tokens}")
except ValueError:
    print("Invalid input ! Please enter a whole number.")