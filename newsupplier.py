from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
class newsupplierClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1100x500+160+130")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="wheat")
        self.root.focus_force()


           # open and resize the image
        img = Image.open("images/d76.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

  
        #================================
        #all variables
        
        self.var_searchby=StringVar() 
        self.var_searchtxt=StringVar() 
               
        self.var_sup_invoice=StringVar()
        self.var_contact=StringVar()
        self.var_name=StringVar()
        self.var_email=StringVar()
        self.var_address=StringVar()

        #====self.root=====
        
        #===========title=====
        title=Label(self.root,text="Supplier Details",font=("times new roman",20,"bold"),bg="darkblue",fg="white",cursor="hand2").place(x=50,y=10,width=1000,height=40)


        #========content======
        #row1===========
        lbl_suplier_invoice=Label(self.root,text="Supplier ID",font=("times new roman",15)).place(x=250,y=80)
        txt_supplier_invoice=Entry(self.root,textvariable=self.var_sup_invoice,font=("times new roman",15),bg="lightyellow").place(x=400,y=80,width=180)
        
        #row2============
        lbl_name=Label(self.root,text="Name",font=("times new roman",15)).place(x=250,y=150)
        txt_gender=Entry(self.root,textvariable=self.var_name,font=("times new roman",15),bg="lightyellow").place(x=400,y=150,width=180)
        

        #row3===========
        lbl_contact = Label(self.root, text="Contact", font=("times new roman", 15)).place(x=250, y=220)
        txt_contact=Entry(self.root,textvariable=self.var_contact,font=("times new roman",15),bg="lightyellow").place(x=400,y=220,width=180)

        #row4===========
        lbl_email = Label(self.root, text="Email-id", font=("times new roman", 15)).place(x=250, y=290)
        txt_email=Entry(self.root,textvariable=self.var_email,font=("times new roman",15),bg="lightyellow").place(x=400,y=290,width=180)

        #row5===========
        lbl_address = Label(self.root, text="Supplier Address", font=("times new roman", 15)).place(x=250, y=360)
        
        self.txt_address=Text(self.root,font=("times new roman",15),bg="lightyellow")
        self.txt_address.place(x=400,y=360,width=300,height=100)

        #row6===========
     
       
        #===button====
        btn_add=Button(self.root,text="Add",command=self.add,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=460,y=490,width=110,height=35)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman",15),bg="gray",fg="white",cursor="hand2").place(x=590,y=490,width=110,height=35)


 
 
#================================================================================
    def add(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()

        error_messages = []  # Store validation error messages

        if not self.validate_email():
            error_messages.append("Invalid email format.")

        if not self.validate_contact():
            error_messages.append("Contact number must have 10 digits")

        
        if not self.validate_id():
            error_messages.append("Invalid Id")

        if not self.validate_name():
            error_messages.append("Invalid name")
    

        if self.var_sup_invoice.get() == "" or self.var_name.get() == "" or self.var_contact.get() == "" or self.var_email.get()=="" or self.txt_address.get('1.0', END)=="":
            error_messages.append("All fields are required")

        if error_messages:
            messagebox.showerror("Validation Error", "\n".join(error_messages), parent=self.root)
            return

        try:
            cur.execute("Select * from supplier where invoice=?", (self.var_sup_invoice.get(),))
            row = cur.fetchone()
            if row != None:
                messagebox.showerror("Error", "Invoice no. already assigned, try different", parent=self.root)
            else:
                cur.execute("Insert into supplier (invoice, name, contact, email, address) values (?, ?, ?, ?, ?)", (
                    self.var_sup_invoice.get(),
                    self.var_name.get(),
                    self.var_contact.get(),
                    self.var_email.get(),
                    self.txt_address.get('1.0', END),
                ))
                con.commit()
                messagebox.showinfo("Success", "Supplier Added Successfully", parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def validate_email(self):
        email = self.var_email.get()
        if email and not email.endswith(".com"):
            
            return False

        return True

    def validate_contact(self):
        contact = self.var_contact.get()
        if contact and len(contact) != 10:
            
            return False

        return True



    def validate_email(self):
        email = self.var_email.get()
        if email and not email.endswith(".com"):
            
            return False
        
        return True
     
    def validate_contact(self):
        contact = self.var_contact.get()
        if contact and len(contact) != 10:
            
            return False

        return True

    def validate_id(self):
        sup_invoice = self.var_sup_invoice.get()
        if sup_invoice and not sup_invoice.isdigit():
                
                return False

        return True

    
      
    def validate_name(self):
        name = self.var_name.get()
        if name and any(char.isdigit() for char in name):
            
            return False

        return True


    def get_data(self,ev):
        f=self.supplierTable.focus()
        content=(self.supplierTable.item(f))
        row=content["values"]
       # print(row)
        self.var_sup_invoice.set(row[0])
        self.var_name.set(row[1])
        self.var_contact.set(row[2])
        self.var_email.set(row[3])
        self.txt_address.delete('1.0',END)
        self.txt_address.insert(END,row[4])
  

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.var_email.set("")
        self.txt_address.delete('1.0',END)
                                                                    
if __name__=="__main__":
    root=Tk()
    obj=newsupplierClass(root)
    root.mainloop()

