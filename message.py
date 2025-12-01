import tkinter as tk
from tkinter import ttk

class User1Window(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("User 1")
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.create_widgets()
        self.load_user_file("user2.txt")

    def create_widgets(self):
        self.user1_label = ttk.Label(self, text="Admin:")
        self.user1_text = tk.Text(self, height=10, width=50)
        self.user1_text.configure(state='disabled')
        self.message_entry = ttk.Entry(self, width=50)
        self.share_button = ttk.Button(self, text="Share", command=self.share_message)
        self.clear_button = ttk.Button(self, text="Clear", command=self.clear_text)

        self.user1_label.grid(row=0, column=0, sticky=tk.E)
        self.user1_text.grid(row=1, column=0, padx=10)
        self.message_entry.grid(row=2, column=0, pady=10)
        self.share_button.grid(row=3, column=0, padx=5)
        self.clear_button.grid(row=4, column=0, padx=5)

    def share_message(self):
        message = self.message_entry.get()
        self.update_user_file("user1.txt", message)
        self.message_entry.delete(0, tk.END)

    def update_user_file(self, file_path, message):
        with open(file_path, "a") as file:
            file.write(message + "\n")

    def clear_text(self):
        self.user1_text.configure(state='normal')
        self.user1_text.delete("1.0", tk.END)
        self.user1_text.configure(state='disabled')

    def load_user_file(self, file_path):
        with open(file_path, "r") as file:
            messages = file.readlines()
            for message in messages:
                message = message.strip()
                self.update_user1_message(message)

    def update_user1_message(self, message):
        self.user1_text.configure(state='normal')
        self.user1_text.insert(tk.END, message + "\n")
        self.user1_text.configure(state='disabled')

# Create an instance of the User1Window class and start the main loop
if __name__ == "__main__":
    root = tk.Tk()
    user1_window = User1Window(root)
    root.mainloop()

