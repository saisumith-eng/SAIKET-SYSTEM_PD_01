import tkinter as tk
from tkinter import messagebox, ttk

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("750x750")

        # Store tasks as list of dictionaries
        self.tasks = []

        # Entry field
        self.task_entry = tk.Entry(root, width=40, font=("Arial", 12))
        self.task_entry.pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Add Task", command=self.add_task, width=12).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Mark Completed", command=self.mark_completed, width=15).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Delete Task", command=self.delete_task, width=12).grid(row=0, column=2, padx=5)

        # Treeview for tasks
        self.tree = ttk.Treeview(root, columns=("Task", "Status"), show="headings", height=15)
        self.tree.heading("Task", text="Task")
        self.tree.heading("Status", text="Status")
        self.tree.column("Task", width=300)
        self.tree.column("Status", width=150)
        self.tree.pack(pady=10)

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text == "":
            messagebox.showwarning("Input Error", "Task cannot be empty!")
            return
        task = {"description": task_text, "status": "Pending"}
        self.tasks.append(task)
        self.update_tree()
        self.task_entry.delete(0, tk.END)

    def mark_completed(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a task to mark as completed")
            return
        index = self.tree.index(selected_item)
        self.tasks[index]["status"] = "Completed"
        self.update_tree()

    def delete_task(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Selection Error", "Please select a task to delete")
            return
        index = self.tree.index(selected_item)
        del self.tasks[index]
        self.update_tree()

    def update_tree(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for task in self.tasks:
            self.tree.insert("", "end", values=(task["description"], task["status"]))


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
