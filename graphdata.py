import tkinter as tk
from tkinter import *
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import sqlite3
class graphdataClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x690+60+10")
        self.root.title("Sri Computer Sales")

        lbl_title = Label(self.root, text="Data Visualization", font=("Times New Roman", 30), bg="darkblue", fg="gold")
        lbl_title.pack(side=TOP, fill=X, padx=10, pady=1)

        # Connect to SQLite database
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()

        # Extract data from database for pie chart
        cur.execute("SELECT category, SUM(qty) FROM product GROUP BY category")
        rows = cur.fetchall()
        pie_labels = [row[0] for row in rows]
        pie_data = [row[1] for row in rows]

        # Create a Figure object for the pie chart
        pie_fig = Figure(figsize=(4, 3), dpi=100)
        pie_plot = pie_fig.add_subplot(111)

        # Filter out categories with quantity 0
        filtered_pie_labels = []
        filtered_pie_data = []
        for i, data in enumerate(pie_data):
            if data > 0:
                filtered_pie_labels.append(pie_labels[i])
                filtered_pie_data.append(data)

        # Create the pie chart
        pie_plot.pie(filtered_pie_data, labels=filtered_pie_labels, autopct='%1.1f%%')
        pie_plot.set_title("Category")

        # Extract data from database for bar chart
        cur.execute("SELECT name, SUM(qty) FROM product WHERE qty > 0 GROUP BY name ORDER BY name ASC")
        rows = cur.fetchall()
        bar_data = [row[1] for row in rows]
        bar_labels = [row[0] for row in rows]

        # Create a Figure object for the bar chart
        bar_fig = Figure(figsize=(4, 3), dpi=100)
        bar_plot = bar_fig.add_subplot(111)

        # Add bars for products with quantity greater than 0
        bar_plot.bar([label for i, label in enumerate(bar_labels) if bar_data[i] > 0],
                     [data for data in bar_data if data > 0], edgecolor='none')
        bar_plot.spines['top'].set_visible(False)
        bar_plot.spines['right'].set_visible(False)

        bar_plot.set_xlabel("Products")
        bar_plot.set_ylabel("Quantity")
        bar_plot.set_title("Product Quantity")

        # Add labels to the bars with vertical text for products with quantity greater than 0
        for i, label in enumerate(bar_plot.get_xticklabels()):
            if bar_data[i] > 0:
                bar_plot.text(i, 0, label.get_text(), rotation=80, ha='center', va='bottom')

        # Create a tkinter canvas for each chart
        pie_canvas = FigureCanvasTkAgg(pie_fig, master=root)
        pie_canvas.get_tk_widget().pack(side=tk.LEFT, fill=tk.BOTH, expand=1)
        bar_canvas = FigureCanvasTkAgg(bar_fig, master=root)
        bar_canvas.get_tk_widget().pack(side=tk.RIGHT, fill=tk.BOTH, expand=1)

        # Create a button
        btn = Button(self.root, text="Click Me",bg="white",fg="white",relief="flat")
        btn.place(x=717, y=590,width=580,height=20)  # Set the x and y coordinates for button placement

        # Start the tkinter event loop
        self.root.mainloop()


if __name__ == "__main__":
    root = tk.Tk()
    obj = graphdataClass(root)
