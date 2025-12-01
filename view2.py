from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
from supplier import supplierClass
from tkinter import Button
class view2Class:
    def __init__(self,root):
        self.root=root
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

        title=Label(self.root,text="Suppliers List",font=("times new roman",25,"bold"),bg="gray",fg="gold").place(x=50,y=160)

  
        #================================
        #all variables
        
        self.var_searchby=StringVar() 
        self.var_searchtxt=StringVar() 
               

        self.var_sup_invoice=StringVar()
        self.var_contact=StringVar()
        self.var_name=StringVar()
        self.var_email=StringVar()
        self.var_address=StringVar()
        self.var_desc=StringVar()
       
        
     #=======Employeedetails===

        emp_frame=Frame(self.root,bd=3,relief=RIDGE,bg="skyblue")
        emp_frame.place(x=0,y=237,relwidth=1,height=200)

        scrolly=Scrollbar(emp_frame,orient=VERTICAL)
        scrollx=Scrollbar(emp_frame,orient=HORIZONTAL)

        self.supplierTable=ttk.Treeview(emp_frame,columns=("invoice","name","contact","email","address"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.supplierTable.xview)
        scrolly.config(command=self.supplierTable.yview)

        self.supplierTable.heading("invoice",text="Invoice No.")
        self.supplierTable.heading("name",text="NAME")
        self.supplierTable.heading("contact",text="Contact")
        self.supplierTable.heading("email",text="Email-Id")
        self.supplierTable.heading("address",text="Address")
             

        self.supplierTable["show"]="headings"

        self.supplierTable.column("invoice",width=90)
        self.supplierTable.column("name",width=100)
        self.supplierTable.column("contact",width=100)
        self.supplierTable.column("email",width=100)
        self.supplierTable.column("address",width=100)
        self.supplierTable.pack(fill=BOTH,expand=1)
        self.supplierTable.bind("<ButtonRelease-1>",self.get_data)


        self.show()

    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select  *  from supplier")
            rows=cur.fetchall()
            self.supplierTable.delete(*self.supplierTable.get_children())
            for row in rows:
                self.supplierTable.insert('',END,values=row)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 

    def get_data(self,ev):
        f=self.supplierTable.focus()
        content=(self.supplierTable.item(f))
        row=content["values"]
       # print(row)
        self.var_sup_invoice.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.var_email.set(row[3])
        self.var_address.set(row[4])
        
        

        edit_button = Button(self.root, text="Edit", command=self.edit_category, font=("gousdy old style", 20), bg="#2196f3", fg="white", cursor="hand2")
        edit_button.place(x=250, y=450, width=100, height=35)

        
        delete_button = Button(self.root, text="Delete", command=self.delete, font=("gousdy old style", 20), bg="red", fg="white", cursor="hand2")
        delete_button.place(x=360, y=450, width=100, height=35)


    def edit_category(self):
        selected_category_id = self.var_sup_invoice.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = supplierClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root)


    def delete(self):  
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_sup_invoice.get()=="":
                messagebox.showerror("Error","Invoice no. Must be required",parent=self.root)
            else:
                cur.execute("Select *  from supplier where  invoice=?",(self.var_sup_invoice.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Invoice No.",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from supplier where invoice=?",(self.var_sup_invoice.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Supplier Deleted Successfully",parent=self.root)  
                        self.show()
                        self.var_sup_invoice.set("")
                        self.var_contact.set("")
                        self.var_name.set("")
                        self.var_email.set("")
                        self.var_address.set("")
                        


        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)      



    def supplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=supplierClass(self.new_win) 

    
   
if __name__=="__main__":
    root=Tk()
    obj=view2Class(root)
    root.mainloop()



