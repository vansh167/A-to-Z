# import json

# student = {
#     "name": "Vansh",
#     "age": 24
# }

# json_data = json.dumps(student)
# print(json_data)


import json

json_data = '{"name": "Vansh", "age": 23}'

student = json.loads(json_data)

print(student)
print(type(student))
print(student["name"])