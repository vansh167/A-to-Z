import json
import os

FILE = "students.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as file:
        json.dump([], file)

def add_student():
    name = input("Enter student name")
    age = int(input("Enter your age"))        
    course = input("Enter course: ")

    with open(FILE, "r") as file:
        students = json.load(file)
    students.append({
        "name": name,
        "age": age,
        "course": course
    })

    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)

    print("Student added successfully!")

def view_students():
    with open(FILE, "r") as file:
        students = json.load(file)

    for student in students:
        print(student["name"], student["age"], student["course"])



while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")        