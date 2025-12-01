from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
from tkcalendar import DateEntry
from datetime import date,timedelta
import re
class updateemployeeClass:
    def __init__(self,root,selected_category_id=""):
        self.root=root
        self.root.geometry("1100x500+160+130")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="lightblue")
        self.root.focus_force()


        # open and resize the image
        img = Image.open("images/d81.jpg")
        #img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

  
        #================================
        #all variables
         
               

        self.var_emp_id=StringVar()
        self.var_gender=StringVar()
        self.var_contact=StringVar()
        self.var_name=StringVar()
        self.var_dob=StringVar()
        self.var_doj=StringVar()
        self.var_email=StringVar()
        self.var_pass=StringVar()
        self.var_utype=StringVar()
        self.var_salary=StringVar()
        


        
        #===========title=====
        title=Label(self.root,text="Employee Details",font=("times new roman",15),bg="darkblue",fg="gold",cursor="hand2").place(x=50,y=50,width=1000)


        #========content======
        #row1===========
        lbl_empid=Label(self.root,text="Emp ID",font=("times new roman",15),bg="lightgray").place(x=50,y=150)
        lbl_gender=Label(self.root,text="Gender",font=("times new roman",15),bg="lightgray").place(x=400,y=150)
        lbl_contact=Label(self.root,text="Contact",font=("times new roman",15),bg="lightgray").place(x=50,y=370)

        txt_empid=Entry(self.root,textvariable=self.var_emp_id,font=("times new roman",15),bg="lightyellow").place(x=150,y=150,width=180)
        txt_gender=Entry(self.root,textvariable=self.var_gender,font=("times new roman",15),bg="white").place(x=500,y=150,width=180)
        cmb_gender=ttk.Combobox(self.root,textvariable=self.var_gender,values=("Select","Male","Female","Other"),state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_gender.place(x=500,y=150,width=180)
        cmb_gender.current(0)
        txt_contact=Entry(self.root,textvariable=self.var_contact,font=("times new roman",15),bg="lightyellow").place(x=150,y=370,width=180)
       
       
        #row2============
        lbl_name=Label(self.root,text="Name",font=("times new roman",15),bg="lightgray").place(x=50,y=220)
      
        lbl_doj=Label(self.root,text="D.O.J",font=("times new roman",15),bg="lightgray").place(x=400,y=230)
    
        txt_name=Entry(self.root,textvariable=self.var_name,font=("times new roman",15),bg="lightyellow").place(x=150,y=220,width=180)
       
 


        txt_doj=DateEntry(self.root,textvariable=self.var_doj,font=("times new roman",15),bg="lightgray",date_pattern="yyyy-mm-dd",maxdate=date.today())
        txt_doj.place(x=500,y=230,width=180)


        #row3===========
        lbl_email=Label(self.root,text="Email",font=("times new roman",15),bg="lightgray").place(x=50,y=290)
      
       

        txt_email=Entry(self.root,textvariable=self.var_email,font=("times new roman",15),bg="lightyellow").place(x=150,y=290,width=180)
    
        #row4===========
        lbl_address=Label(self.root,text="Address",font=("times new roman",15),bg="lightgray").place(x=400,y=370)
        lbl_salary=Label(self.root,text="Salary",font=("times new roman",15),bg="lightgray").place(x=400,y=300)
        
        self.txt_address=Text(self.root,font=("times new roman",15),bg="lightyellow")
        self.txt_address.place(x=500,y=370,width=300,height=60)
        txt_salary=Entry(self.root,textvariable=self.var_salary,font=("times new roman",15),bg="lightyellow").place(x=500,y=300,width=180)
    
    #===button====
      
        btn_update=Button(self.root,text="Update",command=self.update,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=560,y=450,width=110,height=28)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman",15),bg="gray",fg="white",cursor="hand2").place(x=690,y=450,width=110,height=28)


 

        if selected_category_id:
            self.var_emp_id.set(selected_category_id)
            self.get_selected_category()  
#================================================================================

    def add(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            if not self.validate_age():
                return
            elif not self.validate_email():
                return
            elif not self.validate_contact():
                return
            elif not self.validate_password():
                return
            elif self.var_emp_id.get()=="" or self.var_name.get()=="" or self.var_email.get()=="" or self.var_doj.get()=="" or self.var_dob.get()=="" or self.var_contact.get()=="" or self.var_gender.get()=="" or self.var_salary.get()=="" or self.var_utype.get()=="" or self.var_pass.get()=="":
                messagebox.showerror("Error","All Fields are Required",parent=self.root)
                
            elif len(self.var_pass.get()) < 8:
                messagebox.showerror("Error","Password must be atleast 8 characters",parent=self.root)
                   
            else:
                cur.execute("Select *  from employee where  eid=?",(self.var_emp_id.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","This Employee ID already assigned,try different",parent=self.root)
                else:
                    cur.execute("Insert into employee (eid,name,email,gender,contact,dob,doj,pass,utype,address,salary)values(?,?,?,?,?,?,?,?,?,?,?)",(
                                                    self.var_emp_id.get(),
                                                    self.var_name.get(),
                                                    self.var_email.get(),
                                                    self.var_gender.get(),
                                                    self.var_contact.get(),
                                                    self.var_dob.get(),
                                                    self.var_doj.get(),
                                                    self.var_pass.get(),
                                                    self.var_utype.get(),
                                                    self.txt_address.get('1.0',END),
                                                    self.var_salary.get()
                                                                                           

                    ))
                    con.commit()
                    messagebox.showinfo("Success","Employee Added Successfully",parent=self.root)
                    self.show()    
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
        
    def validate_age(self):
        dob = self.var_dob.get()
        if not dob:
            messagebox.showerror("Error", "Please enter Date of Birth")
            return False

        dob = date.fromisoformat(dob)
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if age < 18:
            messagebox.showerror("Error", "Employee must be at least 18 years old")
            return False

        return True
    
   
    def validate_email(self):
        email = self.var_email.get()
        if email and not email.endswith(".com"):
            messagebox.showerror("Error", "Invalid email format. Email must end with '.com'")
            return False

        return True
    
    def validate_contact(self):
        contact = self.var_contact.get()
        if contact and len(contact) != 10:
            messagebox.showerror("Error", "Invalid contact number. Contact number must have 10 digits")
            return False

        return True
    

    def validate_password(self):
        password = self.var_pass.get()
        if password and (not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password)):
            messagebox.showerror("Error", "Invalid password. Password must contain a combination of digits and letters")
            return False

        return True

        
    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select  *  from employee")
            rows=cur.fetchall()


        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 

    
    def get_data(self,ev):
        f=self.EmployeeTable.focus()
        content=(self.EmployeeTable.item(f))
        row=content["values"]
       # print(row)
        self.var_emp_id.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_contact.set(row[4])
        self.var_dob.set(row[5])
        self.var_doj.set(row[6])
        self.var_pass.set(row[7])
        self.var_utype.set(row[8])
        self.txt_address.delete('1.0',END)
        self.txt_address.insert(END,row[9])
        self.var_salary.set(row[10])



    
    def get_selected_category(self):
        selected_category_id = self.var_emp_id.get()
        if selected_category_id:
            # Get the category details from the database using the selected_category_id
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM employee WHERE eid=?", (selected_category_id,))
                row = cur.fetchone()
                if row is not None:
                    self.var_name.set(row[1])
                    self.var_email.set(row[2])
                    self.var_gender.set(row[3])
                    self.var_contact.set(row[4])
                    self.var_dob.set(row[5])
                    self.var_doj.set(row[6])
                    self.var_pass.set(row[7])
                    self.var_utype.set(row[8])
                    self.txt_address.delete('1.0',END)
                    self.txt_address.insert(END,row[9])
                    self.var_salary.set(row[10])


            except Exception as ex:
                messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    
    def edit_category(self):
        selected_category_id = self.var_emp_id.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = updateemployeeClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root)            

    def update(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        
        error_messages = []  # Store validation error messages
        
        if not self.validate_age():
            error_messages.append("Employee must be at least 18 years old")
        
        if not self.validate_email():
            error_messages.append("Invalid email format")
        
        if not self.validate_contact():
            error_messages.append("Contact number must have 10 digits")
        
        if not self.validate_password():
            error_messages.append("Invalid password. Password must contain a combination of digits and letters")

        if not self.validate_name():
            error_messages.append("Invalid name") 

        if not self.validate_salary():
            error_messages.append("Invalid salary")         

        if self.var_emp_id.get() == "" or self.var_name.get() == "" or self.var_email.get() == "" or self.var_doj.get() == "" or self.var_dob.get() == "" or self.var_contact.get() == "" or self.var_gender.get() == "" or self.var_salary.get() == "" or self.var_utype.get() == "" or self.var_pass.get() == "":
            error_messages.append("All fields are required")
            
        if len(self.var_pass.get()) < 8:
            error_messages.append("Password must be at least 8 characters")
        
        if error_messages:
            messagebox.showerror("Validation Error", "\n".join(error_messages), parent=self.root)
            return
        
        try:
            if self.var_emp_id.get()=="":
                messagebox.showerror("Error","Employee ID Must be required",parent=self.root)
            else:
                cur.execute("Select *  from employee where  eid=?",(self.var_emp_id.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Employee ID",parent=self.root)
                else:
                    cur.execute("Update employee set name=?,email=?,gender=?,contact=?,dob=?,doj=?,pass=?,utype=?,address=?,salary=? where eid=?",(
                                                    
                                                    self.var_name.get(),
                                                    self.var_email.get(),
                                                    self.var_gender.get(),
                                                    self.var_contact.get(),
                                                    self.var_dob.get(),
                                                    self.var_doj.get(),
                                                    self.var_pass.get(),
                                                    self.var_utype.get(),
                                                    self.txt_address.get('1.0',END),
                                                    self.var_salary.get(),
                                                    self.var_emp_id.get(),
                                                    
                                                                            

                    ))
                    con.commit()
                    messagebox.showinfo("Success","Employee Updated Successfully",parent=self.root)
                    self.show() 
                      
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    def validate_age(self):
        dob = self.var_dob.get()
        if not dob:
           
            return False

        dob = date.fromisoformat(dob)
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if age < 18:
           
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
    

    def validate_password(self):
        password = self.var_pass.get()
        if password and (not any(char.isdigit() for char in password) or not any(char.isalpha() for char in password)):

            return False

        return True  

    def validate_name(self):
        name = self.var_name.get()
        if name and any(char.isdigit() for char in name):
            
            return False

        return True  
    
    def validate_salary(self):
        salary = self.var_salary.get()
        if salary and not salary.isdigit():
            
            return False

        return True
                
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
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Select")
        self.txt_address.delete('1.0',END)
        self.var_salary.set("")
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()

                                                                        
if __name__=="__main__":
    root=Tk()
    obj=updateemployeeClass(root)
    root.mainloop()
 
