from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3
from tkcalendar import DateEntry
import time
import tempfile
import os
from viewservicenew import viewservicenewClass
from ttkthemes import themed_tk as tk
from ttkthemes import ThemedStyle


class viewservice1Class:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+160+130")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="WHEAT")
        self.root.focus_force()

        # open and resize the image
        img = Image.open("images/d80.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        # =========clock========

        # cur.execute("CREATE TABLE IF NOT EXISTS service(sid INTEGER PRIMARY KEY AUTOINCREMENT,employee text,category text,pname text,mnumber text,desc text,date text,cname text,ccontact text,caddress text,wardate text,warstatus text,replacepart text,endate text,result text,servicecost text)")
        # con.commit()

        # ==product frame==
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.var_sid = StringVar()
        self.var_employee = StringVar()
        self.var_category = StringVar()
        self.employee_list = []
        self.category_list = []
        self.var_pname = StringVar()
        self.var_mnumber = StringVar()
        self.var_desc = StringVar()
        self.var_date = StringVar()
        self.var_cname = StringVar()
        self.var_ccontact = StringVar()
        self.var_caddress = StringVar()
        self.var_wardate = StringVar()
        self.var_warstatus = StringVar()
        self.var_replacepart = StringVar()
        self.var_endate = StringVar()
        self.var_result = StringVar()
        self.var_servicecost = StringVar()
        self.var_totalcost = StringVar()
        # =======Productdetails===

        p_frame = Frame(self.root, bd=3, relief=RIDGE, bg="black", border=5)
        p_frame.place(x=45, y=110, width=1190, height=300)

        scrolly = Scrollbar(p_frame, orient=VERTICAL)
        scrollx = Scrollbar(p_frame, orient=HORIZONTAL)

        self.service_table = ttk.Treeview(
            p_frame,
            columns=(
                "sid",
                "employee",
                "category",
                "pname",
                "mnumber",
                "desc",
                "date",
                "cname",
                "ccontact",
                "caddress",
                "wardate",
                "warstatus",
                "replacepart",
                "endate",
                "result",
                "servicecost",
                "totalcost",
            ),
            yscrollcommand=scrolly.set,
            xscrollcommand=scrollx.set,
        )
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.service_table.xview)
        scrolly.config(command=self.service_table.yview)

        # ,emtext,ccontact text,caddress text,wardate text,warstatus text,replacepart text,endate text,result text,servicecost text)")
        self.service_table.heading("sid", text="S ID")
        self.service_table.heading("employee", text="Technician")
        self.service_table.heading("category", text="Category")
        self.service_table.heading("pname", text="Product Name")
        self.service_table.heading("mnumber", text="Serial Number")
        self.service_table.heading("desc", text="Description")
        self.service_table.heading("date", text="Recived Date")
        self.service_table.heading("cname", text="Customer Name")
        self.service_table.heading("ccontact", text="Contact")
        self.service_table.heading("caddress", text="Address")
        self.service_table.heading("wardate", text="Warrenty")
        self.service_table.heading("warstatus", text="Status")
        self.service_table.heading("replacepart", text="Replaced")
        self.service_table.heading("endate", text="Delivered")
        self.service_table.heading("result", text="Replace Cost")
        self.service_table.heading("servicecost", text="Service Price")
        self.service_table.heading("totalcost", text="Total Price")

        self.service_table["show"] = "headings"

        self.service_table.column("sid", width=90)
        self.service_table.column("employee", width=100)
        self.service_table.column("category", width=100)
        self.service_table.column("pname", width=100)
        self.service_table.column("mnumber", width=100)
        self.service_table.column("desc", width=100)
        self.service_table.column("date", width=100)
        self.service_table.column("cname", width=100)
        self.service_table.column("ccontact", width=100)
        self.service_table.column("caddress", width=100)
        self.service_table.column("wardate", width=100)
        self.service_table.column("warstatus", width=100)
        self.service_table.column("replacepart", width=100)
        self.service_table.column("endate", width=100)
        self.service_table.column("result", width=100)
        self.service_table.column("servicecost", width=100)
        self.service_table.column("totalcost")
        self.service_table.pack(fill=BOTH, expand=1)
        self.service_table.bind("<ButtonRelease-1>", self.get_data)

        self.show()

    def show(self):
        con = sqlite3.connect(database=r"ims.db")
        cur = con.cursor()
        try:
            cur.execute("select  *  from service")
            rows = cur.fetchall()
            self.service_table.delete(*self.service_table.get_children())
            for row in rows:
                self.service_table.insert("", END, values=row)

        except Exception as ex:
            messagebox.showerror(
                "Error", f"Error due to : {str(ex)}", parent=self.root
            )

    def get_data(self, ev):
        f = self.service_table.focus()
        content = self.service_table.item(f)
        row = content["values"]
        self.var_sid.set(row[0])
        self.var_pname.set(row[3])
        self.var_mnumber.set(row[4])

        self.var_cname.set(row[7])

        self.var_replacepart.set(row[12])
        self.var_endate.set(row[13])
        self.var_result.set(row[14])
        self.var_servicecost.set(row[15])
        self.var_totalcost.set(row[16])

        delet_button = Button(
            self.root,
            text="Delete",
            command=self.delete,
            font=("gousdy old style", 20),
            bg="#2196f3",
            fg="white",
            cursor="hand2",
        )
        delet_button.place(x=500, y=430, width=100, height=35)

        delet_button = Button(
            self.root,
            text="Delete All",
            command=self.delete_all,
            font=("gousdy old style", 15),
            bg="red",
            fg="white",
            cursor="hand2",
        )
        delet_button.place(x=650, y=430, width=100, height=35)
        

    def edit_category(self):
        selected_category_id = self.var_sid.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = viewservicenewClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning(
                "Warning", "Please select a category to edit.", parent=self.root
            )

    def viewservicenew(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = viewservicenewClass(self.new_win)
            

                
    def delete(self):  
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_sid.get()=="":
                messagebox.showerror("Error","select service from the list",parent=self.root)
            else:
                cur.execute("Select *  from service where  sid=?",(self.var_sid.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Service Product",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from service where sid=?",(self.var_sid.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Service Product Deleted Successfully",parent=self.root)  
                        
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

    def delete_all(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            op = messagebox.askyesno("Confirm", "Do you really want to delete all records?", parent=self.root)
            if op == True:
                cur.execute("DELETE FROM service")
                con.commit()
                messagebox.showinfo("Delete", "All records deleted successfully", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)
            

if __name__ == "__main__":
    root = tk.ThemedTk()
    root.get_themes()
    root.set_theme("yaru")
    obj = viewservice1Class(root)
    root.mainloop()
