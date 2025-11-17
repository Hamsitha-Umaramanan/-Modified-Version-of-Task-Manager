import json
import tkinter as tk
from tkinter import ttk, messagebox

FILE_NAME = "tasks.json"

#Date Validation
def is_valid_date(date_str):
    if len(date_str) != 8 or not date_str.isdigit():
        return False
    year = int(date_str[:4])
    month = int(date_str[4:6])
    day = int(date_str[6:8])
    if not (1 <= month <= 12 and 1 <= day <= 31):
        return False
    return True

#Task Handling Functions 
def load_tasks():
    try:
        with open(FILE_NAME, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task(name, description, priority, due_date):
    task = {
        "name": name,
        "description": description,
        "priority": priority,
        "due_date": due_date
    }
    tasks.append(task)
    save_tasks(tasks)

def update_task(index, name, description, priority, due_date):
    if 0 <= index < len(tasks):
        tasks[index] = {
            "name": name,
            "description": description,
            "priority": priority,
            "due_date": due_date
        }
        save_tasks(tasks)

def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
        save_tasks(tasks)

#GUI Functions 
def add_task_gui():
    name = name_entry.get()
    desc = desc_entry.get()
    prio = priority_entry.get()
    due = due_date_entry.get()

    if not is_valid_date(due):
        messagebox.showerror("Invalid Date", "Due Date must be in YYYYMMDD format and valid (e.g., 20250420).")
        return

    if name:
        add_task(name, desc, prio, due)
        update_tree()
        clear_fields()

def update_task_gui():
    selected = tree.selection()
    if selected:
        index = tree.index(selected[0])
        name = name_entry.get()
        desc = desc_entry.get()
        prio = priority_entry.get()
        due = due_date_entry.get()

        if not is_valid_date(due):
            messagebox.showerror("Invalid Date", "Due Date must be in YYYYMMDD format and valid (e.g., 20250420).")
            return

        update_task(index, name, desc, prio, due)
        update_tree()
        clear_fields()
    else:
        messagebox.showwarning("Warning", "No task selected!")

def delete_task_gui():
    selected = tree.selection()
    if selected:
        index = tree.index(selected[0])
        delete_task(index)
        update_tree()
        clear_fields()
    else:
        messagebox.showwarning("Warning", "No task selected!")

def on_tree_select(event):
    selected = tree.selection()
    if selected:
        index = tree.index(selected[0])
        task = tasks[index]
        name_entry.delete(0, tk.END)
        name_entry.insert(0, task["name"])
        desc_entry.delete(0, tk.END)
        desc_entry.insert(0, task["description"])
        priority_entry.delete(0, tk.END)
        priority_entry.insert(0, task["priority"])
        due_date_entry.delete(0, tk.END)
        due_date_entry.insert(0, task["due_date"])

def clear_fields():
    name_entry.delete(0, tk.END)
    desc_entry.delete(0, tk.END)
    priority_entry.delete(0, tk.END)
    due_date_entry.delete(0, tk.END)

def update_tree():
    for row in tree.get_children():
        tree.delete(row)
    for task in tasks:
        tree.insert("", tk.END, values=(task["name"], task["description"], task["priority"], task["due_date"]))

#Main Program 
tasks = load_tasks()

root = tk.Tk()
root.title("Simple Task Manager")

#Input Fields
tk.Label(root, text="Name").grid(row=0, column=0, sticky='e')
name_entry = tk.Entry(root)
name_entry.grid(row=0, column=1)

tk.Label(root, text="Description").grid(row=1, column=0, sticky='e')
desc_entry = tk.Entry(root)
desc_entry.grid(row=1, column=1)

tk.Label(root, text="Priority").grid(row=2, column=0, sticky='e')
priority_entry = tk.Entry(root)
priority_entry.grid(row=2, column=1)

tk.Label(root, text="Due Date (YYYYMMDD)").grid(row=3, column=0, sticky='e')
due_date_entry = tk.Entry(root)
due_date_entry.grid(row=3, column=1)

#Buttons
tk.Button(root, text="Add Task", command=add_task_gui).grid(row=4, column=0, columnspan=2, pady=5)
tk.Button(root, text="Update Task", command=update_task_gui).grid(row=5, column=0, columnspan=2, pady=5)
tk.Button(root, text="Delete Task", command=delete_task_gui).grid(row=6, column=0, columnspan=2, pady=5)

#Task List Display
tree = ttk.Treeview(root, columns=("Name", "Description", "Priority", "Due Date"), show="headings")
for col in ("Name", "Description", "Priority", "Due Date"):
    tree.heading(col, text=col)
    tree.column(col, width=120)
tree.grid(row=7, column=0, columnspan=2, pady=10)

tree.bind("<<TreeviewSelect>>", on_tree_select)

update_tree()
root.mainloop()

