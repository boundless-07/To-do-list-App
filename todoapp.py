import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x450")
root.config(bg="lightblue")

tasks = []

def add_task():
    task = task_entry.get()
    priority = priority_var.get()
    if task:
        tasks.append((task, priority))
        index = task_listbox.size()
        task_listbox.insert(tk.END, f"{task} ({priority})")
        color = {"Low": "lightgreen", "Medium": "yellow", "High": "lightcoral"}.get(priority, "white")
        task_listbox.itemconfig(index, {'bg': color})
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning","Task cannot be empty!")

def remove_task():
    try:
        selected_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_index)
        del tasks[selected_index]
    except IndexError:
        messagebox.showwarning("Warning", "No task selected!")

# Configure grid columns for centering
root.columnconfigure(0, weight=1)
root.columnconfigure(1, weight=1)

# Task Entry
task_entry = tk.Entry(root)
task_entry.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="ew")

# Buttons centered using columnspan and sticky
add_button = tk.Button(root, text="Add Task", command=add_task)
add_button.grid(row=1, column=0, padx=5, pady=5, sticky="ew")

remove_button = tk.Button(root, text="Remove Task", command=remove_task)
remove_button.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

# Priority Label and Dropdown
priority_label = tk.Label(root, text="Priority:")
priority_label.grid(row=2, column=0, padx=10, pady=5, sticky="e")

priority_var = tk.StringVar(value="Medium")
priority_menu = tk.OptionMenu(root, priority_var, "Low", "Medium", "High")
priority_menu.grid(row=2, column=1, padx=10, pady=5, sticky="w")

# Task Listbox
task_listbox = tk.Listbox(root, height=15)
task_listbox.grid(row=3, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

# Configure row and column weights
root.rowconfigure(3, weight=1)

root.mainloop()   
