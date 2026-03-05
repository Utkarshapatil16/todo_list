def show_menu():
    print("\n--- TO DO LIST MENU ---")
    print("1.Add Tasks")
    print("2.View Tasks")
    print("3.Delete Task")
    print("4.Update Task")
    print("5.Exit")

def add_task():
    task = input("Enter new task:")
    with open("tasks.txt","a") as file:
        file.write(task+"\n")
        print("Task added successfully!")

def view_tasks():
    try:
        with open("tasks.txt","r") as file :
            tasks = file.readlines()
            if not tasks:
                print("No tasks found.")
            else:
                print("\nYour Tasks:")
                for i,task in enumerate(tasks,start=1):
                    print(f"{i}.{task.strip()}")
    except FileNotFoundError:
        print("No tasks file found.")

def delete_tasks():
     view_tasks()
     try:
         task_no = int(input("Enter task number to delete:"))
         with open("tasks.txt","r")as file:
             tasks = file.readlines()
             if 1 <=task_no <= len(tasks):
                 removed = tasks.pop(task_no - 1)
                 with open("tasks.txt","W") as file:
                     file.writelines(tasks)
                     print(f"Removed task:{removed.strip()}")
             else:
                 print("Invalid task number.")
     except ValueError:
         print("Please enter a number.")

def update_task():
    view_tasks()
    try:
        task_no = int(input("Enter task number to update:"))
        with open("tasks.txt","r")as file:
            tasks = file.readline()

            if 1<= task_no <=len(tasks):
                new_task = input("Enter new task text:")
                tasks[task_no - 1] = new_task +"\n"
                with open("tasks.txt","W")as file:
                    file.writelines(tasks)
                    print("Task updated Successfully!")
            else:
                print("Invalid task number.")
    except ValueError:
        print("Please enter a number.")

while True:
    show_menu()
    choice = input("Enter your choice(1-4):")
    if choice == "1":
        add_tasks()
    elif choice == "2":
        view_tasks()
    elif choice== "3":
         delete_task()
    elif choice == "4":
        print("Existing...Goodbye!")
        break
    else:
        print("Invalid choice.Try again.")

