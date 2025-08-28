import tkinter as tk
from tkinter import messagebox, filedialog
import os

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x450")
        self.root.resizable(False, False)

        self.tasks = []

        # Title Label
        tk.Label(self.root, text="My To-Do List", font=("Arial", 18, "bold")).pack(pady=10)

        # Task Entry
        self.task_entry = tk.Entry(self.root, font=("Arial", 14))
        self.task_entry.pack(pady=5, padx=10, fill=tk.X)

        # Buttons Frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=5)

        tk.Button(button_frame, text="Add Task", command=self.add_task, width=12).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Delete Task", command=self.delete_task, width=12).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Save Tasks", command=self.save_tasks, width=12).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(button_frame, text="Load Tasks", command=self.load_tasks, width=12).grid(row=1, column=1, padx=5, pady=5)

        # Task Listbox
        self.task_listbox = tk.Listbox(self.root, selectmode=tk.SINGLE, font=("Arial", 12), height=15)
        self.task_listbox.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    def add_task(self):
        task = self.task_entry.get()
        if task:
            self.task_listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def delete_task(self):
        selected = self.task_listbox.curselection()
        if selected:
            self.task_listbox.delete(selected)
        else:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def save_tasks(self):
        tasks = self.task_listbox.get(0, tk.END)
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, 'w') as f:
                for task in tasks:
                    f.write(task + "\n")
            messagebox.showinfo("Success", "Tasks saved successfully!")

    def load_tasks(self):
        file_path = filedialog.askopenfilename(defaultextension=".txt",
                                               filetypes=[("Text Files", "*.txt")])
        if file_path and os.path.exists(file_path):
            self.task_listbox.delete(0, tk.END)
            with open(file_path, 'r') as f:
                for line in f:
                    self.task_listbox.insert(tk.END, line.strip())

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
