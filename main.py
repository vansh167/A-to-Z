
tasks = []

while True:
    print("\n========== TODO APP ==========")
    choice = input("Enter your choice: ")


    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task Added Successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available!")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")


