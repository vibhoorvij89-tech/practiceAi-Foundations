a=["user Writing Prompt","prompt Submitted","prompt send to llm","user get the output"]
for i in a:
    print(f"Prompt Sequence {i}")
b=[1,2,3,4,5,6,7,8,9,10]
for i in b:
    print(f"Numbers:- {i}")

# #Finding even numbers
for i in range (1,51):
    if i%2==0:
        print(i)

# # Finding odd numbers
for i in range (1,51):
    if i%2 !=0:
        print(i)

# Multiplication table a number by user
n=int(input("Enter a number:-"))
for i in range (1,11):
    print(n,"x",i,"=",n*i)

# Printing name in single line
name=input("Enter your name:-")
for i in name:
    print(i)

# printing elements of list
a=[10,20,30,35,40]
for i in a:
    print(i)

# Range program
for i in range(1,10):
    print(i)

# Range with 1 argument:
for i in range(5):
    print(i)

# Range with 2 argument:
for i in range (1,16):
    print(i)

# Range with 3 argument:
for i in range(1,16,2):
    print(i)