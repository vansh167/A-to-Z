# import json

# student = {
#     "name": "Vansh",
#     "age": 24
# }

# json_data = json.dumps(student)
# print(json_data)


# import json

# json_data = '{"name": "Vansh", "age": 23}'

# student = json.loads(json_data)

# print(student)
# print(type(student))
# print(student["name"])

# import json

# student = {
#     "name": "Vansh",
#     "age": 23,
#     "course": "MCA"
# }

# # Save data
# with open("mydata.json", "w") as file:
#     json.dump(student, file, indent=4)

# print("Data saved successfully!")

# # Read data
# with open("mydata.json", "r") as file:
#     data = json.load(file)

# print("Student Name:", data["name"])
# print("Course:", data["course"])