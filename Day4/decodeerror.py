import json
# data='{"name":"Vibhoor","age":}'
# result=json.loads(data)
# print(result)

try:
    data='{"name":"Vibhoor","age":20}'
    result=json.loads(data)
    print(type(result))
    print(type(data))

except json.JSONDecodeError:
    print("Invalid JSON format!")