# KEY 
student={
    "name":"Vibhoor",
    "age":19
}
# print(student["marks"])

try:
    print(student["marks"])
except KeyError:
    print("key not Found")
