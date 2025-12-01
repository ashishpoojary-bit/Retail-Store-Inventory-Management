from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from viewcat import viewcatClass

class view3Class:
    def __init__(self, root):
        self.root = root
        self.root.geometry("600x600+650+30")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="wheat")
        self.root.focus_force()

        # open and resize the image
        img = Image.open("images/d81.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        title = Label(self.root, text="Category List", font=("times new roman",25, "bold"), bg="gray", fg="gold").place(x=50, y=160)

        # ====variable======
        self.var_cat_id = StringVar()
        self.var_name = StringVar()

        # ======Category details======
        cat_frame = Frame(self.root, bd=3,relief=RIDGE, bg="skyblue")
        cat_frame.place(x=0, y=237, relwidth=1, height=200)

        scrolly = Scrollbar(cat_frame, orient=VERTICAL)
        scrollx = Scrollbar(cat_frame, orient=HORIZONTAL)

        self.category_table = ttk.Treeview(cat_frame, columns=("cid", "name"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.category_table.xview)
        scrolly.config(command=self.category_table.yview)

        self.category_table.heading("cid", text="C ID")
        self.category_table.heading("name", text="NAME")
        self.category_table["show"] = "headings"
        self.category_table.column("cid", width=90)
        self.category_table.column("name", width=100)
        self.category_table.pack(fill=BOTH, expand=1)
        self.category_table.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    def show(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            cur.execute("select  *  from category")
            rows = cur.fetchall()
            self.category_table.delete(*self.category_table.get_children())
            for row in rows:
                self.category_table.insert('', END, values=row)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def get_data(self, ev):
        f = self.category_table.focus()
        content = self.category_table.item(f)
        row = content["values"]
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])

        edit_button = Button(self.root, text="Edit", command=self.edit_category, font=("gousdy old style", 20), bg="#2196f3", fg="white", cursor="hand2")
        edit_button.place(x=250, y=450, width=100, height=35)

        
        delete_button = Button(self.root, text="Delete", command=self.delete, font=("gousdy old style", 20), bg="red", fg="white", cursor="hand2")
        delete_button.place(x=360, y=450, width=100, height=35)


    def edit_category(self):
        selected_category_id = self.var_cat_id.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = viewcatClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root)

    def delete(self):  
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_cat_id.get()=="":
                messagebox.showerror("Error","Please select category from the least",parent=self.root)
            else:
                cur.execute("Select *  from category where  cid=?",(self.var_cat_id.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Error,please try again",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from category where cid=?",(self.var_cat_id.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Category Deleted Successfully",parent=self.root)  
                        self.show()
                        self.var_cat_id.set("")
                        self.var_name.set("")
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


if __name__=="__main__":
    root = Tk()
    obj = view3Class(root)
    root.mainloop()
