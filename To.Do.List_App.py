import tkinter as tk
from tkinter import messagebox

# -----------------------------
# To-Do List Application
# -----------------------------
class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.config(bg="#f5f5f5")

        # Heading
        tk.Label(self.root, text="📝 To-Do List", font=("Arial", 20, "bold"), bg="#f5f5f5", fg="#333").pack(pady=10)

        # Frame for entry and buttons
        frame = tk.Frame(self.root, bg="#f5f5f5")
        frame.pack(pady=10)

        self.task_entry = tk.Entry(frame, width=25, font=("Arial", 14))
        self.task_entry.grid(row=0, column=0, padx=10)

        add_btn = tk.Button(frame, text="Add Task", command=self.add_task, bg="#007bff", fg="white", font=("Arial", 12), width=10)
        add_btn.grid(row=0, column=1)

        # Listbox for tasks
        self.listbox = tk.Listbox(self.root, width=40, height=15, font=("Arial", 12), selectbackground="#007bff", selectforeground="white")
        self.listbox.pack(pady=10)

        # Buttons for operations
        btn_frame = tk.Frame(self.root, bg="#f5f5f5")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Delete Task", command=self.delete_task, bg="#dc3545", fg="white", width=12).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Clear All", command=self.clear_tasks, bg="#6c757d", fg="white", width=12).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Save List", command=self.save_tasks, bg="#28a745", fg="white", width=12).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Load List", command=self.load_tasks, bg="#17a2b8", fg="white", width=12).grid(row=0, column=3, padx=5)

        self.load_tasks()

    def add_task(self):
        task = self.task_entry.get().strip()
        if task == "":
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        self.listbox.insert(tk.END, task)
        self.task_entry.delete(0, tk.END)

    def delete_task(self):
        try:
            selected_index = self.listbox.curselection()[0]
            self.listbox.delete(selected_index)
        except IndexError:
            messagebox.showinfo("Info", "Please select a task to delete.")

    def clear_tasks(self):
        self.listbox.delete(0, tk.END)

    def save_tasks(self):
        tasks = self.listbox.get(0, tk.END)
        with open("tasks.txt", "w") as f:
            for task in tasks:
                f.write(task + "\n")
        messagebox.showinfo("Saved", "Tasks saved successfully!")

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as f:
                for line in f:
                    self.listbox.insert(tk.END, line.strip())
        except FileNotFoundError:
            pass


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
