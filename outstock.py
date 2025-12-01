from tkinter import*
import tkinter as tk
from tkinter import ttk
from PIL import Image,ImageTk
import sqlite3
import csv
from ttkthemes import ThemedStyle


class outstockClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("500x300+300+200")
        self.root.title("Zero Quantity Products")



        # Configure the theme style
        style = ThemedStyle(self.root)
        style.set_theme("arc")

        # Create a frame to hold the content
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill=tk.BOTH, expand=True)

        lbl_title = ttk.Label(frame, text="Out of Stock Products", font=("Times New Roman", 20))
        lbl_title.pack(side=tk.TOP, fill=tk.X, pady=10)

        # Connect to SQLite database
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()

        # Extract data from the database for zero quantity products
        cur.execute("SELECT name FROM product WHERE qty = 0")
        rows = cur.fetchall()

        # Create a treeview to display the zero quantity products
        self.treeview = ttk.Treeview(frame, columns=("ProductName"), selectmode="none")
        self.treeview.heading("#0", text="ID")
        self.treeview.column("#0", width=50, anchor=tk.CENTER)
        self.treeview.heading("ProductName", text="Product Name")
        self.treeview.column("ProductName", width=300, anchor=tk.W)
        self.treeview.pack(pady=20)

        # Insert the zero quantity product names into the treeview
        for i, row in enumerate(rows, start=1):
            self.treeview.insert("", tk.END, text=str(i), values=(row[0],))

        # Create a button to save the zero quantity products
       # btn_save = ttk.Button(frame, text="Save", command=self.save_zero_quantity_products)
        #btn_save.pack(pady=10)

    def save_zero_quantity_products(self):
        # Connect to SQLite database
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()

        # Extract data from the database for zero quantity products
        cur.execute("SELECT name FROM product WHERE qty = 0")
        rows = cur.fetchall()

        # Save zero quantity product names in a CSV file
        with open('zero_quantity_products.csv', 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Product Name'])
            writer.writerows(rows)


if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="lightgray")

    obj = outstockClass(root)
    root.mainloop()
