import tkinter as tk
from tkinter import ttk

def share_message():
    message = message_entry.get()
    update_user_file("user2.txt", message)
    message_entry.delete(0, tk.END)

def update_user_file(file_path, message):
    with open(file_path, "a") as file:
        file.write(message + "\n")

def clear_text():
    user2_text.configure(state='normal')
    user2_text.delete("1.0", tk.END)
    user2_text.configure(state='disabled')

# Create the main window for User 2
window2 = tk.Tk()
window2.title("User 2")

# Apply a theme
style = ttk.Style()
style.theme_use('clam')

# Create labels
user2_label = ttk.Label(window2, text="Employee:")

# Create text area
user2_text = tk.Text(window2, height=10, width=50)
user2_text.configure(state='disabled')

# Create entry field
message_entry = ttk.Entry(window2, width=50)

# Create buttons
share_button = ttk.Button(window2, text="Share", command=share_message)
clear_button = ttk.Button(window2, text="Clear", command=clear_text)

# Grid layout
user2_label.grid(row=0, column=0, sticky=tk.E)
user2_text.grid(row=1, column=0, padx=10)
message_entry.grid(row=2, column=0, pady=10)
share_button.grid(row=3, column=0, padx=5)
clear_button.grid(row=5, column=0, padx=5)

def load_user_file(file_path):
    with open(file_path, "r") as file:
        messages = file.readlines()
        for message in messages:
            message = message.strip()
            update_user2_message(message)

def update_user2_message(message):
    user2_text.configure(state='normal')
    user2_text.insert(tk.END, message + "\n")
    user2_text.configure(state='disabled')

# Load User 1's file
load_user_file("user1.txt")

# Start the main loop for User 2
window2.mainloop()
