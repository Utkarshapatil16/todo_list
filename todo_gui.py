import tkinter as tk
from tkinter import messagebox

FILE_NAME = "tasks.txt"

def load_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            return file.readlines()
    except FileNotFoundError:
             return[]

def save_tasks(tasks):
    with open(FILE_NAME ,"W")as file:
        file.writelines(tasks)

def add_task():
    task = entry.get()
    if task == "":
        messagebox.showwarning("Warning","Task cannot be empty")
        return

    tasks = load_tasks()
    tasks.append(task+"\n")
    save_tasks(tasks)
    entry.delete(0,tk.END)
    show_tasks()

def delete_task():
    try:
        selected = listbox.curselection()[0]
        tasks = load_tasks()
        tasks.pop(selected)
        save_tasks(tasks)
        show_tasks()
    except IndexError:
        messagebox.showwarning("Warning", "Select a task to delete")

def update_task():
    try:
        selected = listbox.curselection()[0]
        new_task = entry.get()
        if new_task =="":
            messagebox.showwarning("Warning", "Task cannot be empty")
            return
        tasks = load_tasks()
        tasks[selected] = new_task + "\n"
        save_tasks(tasks)
    except IndexError:
        messagebox.showwarning("Warning","Select a task to update")

def show_tasks():
    listbox.delete(0,tk.END)
    tasks = load_tasks()
    for task in tasks:
        listbox.insert(tk.END,task.strip())

root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x400")

entry = tk.Entry(root,width=30)
entry.pack(pady=10)

tk.Button(root,text="Add Task", width=20,command=add_task).pack(pady=5)
tk.Button(root,text="Update Task",width=20,command=update_task).pack(pady=5)
tk.Button(root,text="Delete Task",width=20,command=delete_task).pack(pady=5)

listbox = tk.Listbox(root,width=40,height=10)
listbox.pack(pady=10)

show_tasks()
root.mainloop()



