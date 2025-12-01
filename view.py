from tkinter import *
from PIL import Image, ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk, messagebox
import sqlite3
from updateemployee import updateemployeeClass

class viewClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("600x600+650+30")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="White")
        self.root.focus_force()


        
            # open and resize the image
        img = Image.open("images/d81.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        title=Label(self.root,text="Employee List",font=("times new roman",25,"bold"),bg="gray",fg="gold").place(x=50,y=160)


        # all variables
        self.var_searchby = StringVar()
        self.var_searchtxt = StringVar()

        self.var_emp_id = StringVar()
        self.var_contact = StringVar()
        self.var_name = StringVar()
        self.var_doj = StringVar()
        self.var_address = StringVar()
        self.var_salary = StringVar()
        self.var_email = StringVar()

     
        # Employee details frame
        emp_frame = Frame(self.root, bd=3,relief=RIDGE,bg="skyblue")
        emp_frame.place(x=0, y=237, relwidth=1, height=200)

        # Treeview scrollbars
        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)

        # Employee details table
        self.EmployeeTable = ttk.Treeview(emp_frame, columns=("eid", "name", "email", "contact", "doj","address","salary"),yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.EmployeeTable.xview)
        scrolly.config(command=self.EmployeeTable.yview)

        self.EmployeeTable.heading("eid", text="EMP ID")
        self.EmployeeTable.heading("name", text="NAME")
        self.EmployeeTable.heading("email", text="EMAIL")
        self.EmployeeTable.heading("contact", text="CONTACT")
        self.EmployeeTable.heading("doj", text="DOJ")
        self.EmployeeTable.heading("address", text="ADDRESS")
        self.EmployeeTable.heading("salary", text="SALARY")

      
        self.EmployeeTable["show"] = "headings"

        self.EmployeeTable.column("eid", width=70)
        self.EmployeeTable.column("name", width=90)
        self.EmployeeTable.column("email", width=180)
        self.EmployeeTable.column("contact", width=80)
        self.EmployeeTable.column("doj", width=80)
        self.EmployeeTable.column("address", width=80)
        self.EmployeeTable.column("salary", width=80)
       
        self.EmployeeTable.pack(fill=BOTH, expand=1)
        self.EmployeeTable.bind("<ButtonRelease-1>", self.get_data)



        self.show()

    def show(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            cur.execute("select eid, name, email, contact, doj,address,salary,month,year,days,absent,medical,pf,convence,net from employee")
            rows = cur.fetchall()
            self.EmployeeTable.delete(*self.EmployeeTable.get_children())
            for row in rows:
                self.EmployeeTable.insert('', END, values=row)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)



    def get_data(self, ev):
        f = self.EmployeeTable.focus()
        content = (self.EmployeeTable.item(f))
        row = content["values"]
        # print(row)
        self.var_emp_id.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_contact.set(row[3])
        self.var_doj.set(row[4])
        self.var_address.set(row[5])
        self.var_salary.set(row[6])
   
    

        edit_button = Button(self.root, text="Edit", command=self.edit_category, font=("gousdy old style", 20), bg="#2196f3", fg="white", cursor="hand2")
        edit_button.place(x=250, y=450, width=100, height=35)

        
        delete_button = Button(self.root, text="Delete", command=self.delete, font=("gousdy old style", 20), bg="red", fg="white", cursor="hand2")
        delete_button.place(x=360, y=450, width=100, height=35)


    def edit_category(self):
        selected_category_id = self.var_emp_id.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = updateemployeeClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root)        
    
    
    def delete(self):  
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_emp_id.get()=="":
                messagebox.showerror("Error","Employee ID Must be required",parent=self.root)
            else:
                cur.execute("Select *  from employee where  eid=?",(self.var_emp_id.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Employee ID",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from employee where eid=?",(self.var_emp_id.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Employee Deleted Successfully",parent=self.root)  
                        
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
            

if __name__ == "__main__":
    root = Tk()
    obj = viewClass(root)
    root.mainloop()