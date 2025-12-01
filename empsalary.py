from tkinter import*
from tkinter import ttk,messagebox
import sqlite3
from tkcalendar import DateEntry
from PIL import Image,ImageTk
import time
import os
import tempfile
class empsalary:
    def __init__(self,root,selected_category_id=""):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="light yellow")
        title=Label(self.root,text="Employee Payroll Management",font=("times new roman",30,"bold"),bg="#262626",fg="white",anchor="w",padx=10).place(x=0,y=0,relwidth=1)

        

        Frame1=Frame(self.root,bd=0,relief=RIDGE,bg="white")
        Frame1.place(x=10,y=60,width=600,height=570)

        self.phone_image=ImageTk.PhotoImage(file="images/d80.jpg")
        self.lbl_Phone_image=Label(Frame1,image=self.phone_image,bd=0).place(x=0,y=0)

        Frame2=Frame(self.root,bd=0,relief=RIDGE,bg="white")
        Frame2.place(x=615,y=60,width=650,height=320)

        self.phone1_image=ImageTk.PhotoImage(file="images/d80.jpg")
        self.lbl_Phone1_image=Label(Frame2,image=self.phone1_image,bd=0).place(x=0,y=0)

        Frame3=Frame(self.root,bd=0,relief=RIDGE,bg="white")
        Frame3.place(x=680,y=385,width=520,height=240)

        self.phone2_image=ImageTk.PhotoImage(file="images/d75.jpg")
        self.lbl_Phone2_image=Label(Frame3,image=self.phone2_image,bd=0).place(x=0,y=0)

       
          #all variables
        
 
        self.var_emp_id=StringVar()
        self.var_contact=StringVar()
        self.var_name=StringVar()
        self.var_dob=StringVar()
        self.var_doj=StringVar()
        self.var_email=StringVar()
        
        
 
        lbl_empid=Label(Frame1,text="Emp ID",font=("times new roman",15),bg="gray").place(x=50,y=90)
        txt_empid=Entry(Frame1,textvariable=self.var_emp_id,font=("times new roman",15),bg="lightyellow").place(x=150,y=90,width=180)

        lbl_name=Label(Frame1,text="Name",font=("times new roman",15),bg="gray").place(x=50,y=150)
        lbl_dob=Label(Frame1,text="D.O.B",font=("times new roman",15),bg="gray").place(x=50,y=210)
        lbl_doj=Label(Frame1,text="D.O.J",font=("times new roman",15),bg="gray").place(x=50,y=270)
    
        txt_name=Entry(Frame1,textvariable=self.var_name,font=("times new roman",15),bg="lightyellow").place(x=150,y=150,width=180)
        txt_dob=Entry(Frame1,textvariable=self.var_dob,font=("times new roman",15),bg="lightyellow").place(x=150,y=210,width=180)
        txt_doj=Entry(Frame1,textvariable=self.var_doj,font=("times new roman",15),bg="lightyellow").place(x=150,y=270,width=180)

        lbl_contact=Label(Frame1,text="Contact",font=("times new roman",15),bg="gray").place(x=50,y=330)
        txt_contact=Entry(Frame1,textvariable=self.var_contact,font=("times new roman",15),bg="lightyellow").place(x=150,y=330,width=180)

        lbl_email=Label(Frame1,text="Email",font=("times new roman",15),bg="gray").place(x=50,y=390)
        txt_email=Entry(Frame1,textvariable=self.var_email,font=("times new roman",15),bg="lightyellow").place(x=150,y=390,width=250)
    
        
        lbl_address=Label(Frame1,text="Address",font=("times new roman",15),bg="gray").place(x=50,y=450)
        self.txt_address=Text(Frame1,font=("times new roman",15),bg="lightyellow")
        self.txt_address.place(x=150,y=450,width=300,height=60)

        self.var_month=StringVar()
        self.var_year=StringVar()
        self.var_salary=StringVar()
        self.var_days=StringVar()
        self.var_absent=StringVar()
        self.var_medical=StringVar()
        self.var_pf=StringVar()
        self.var_convence=StringVar()
        self.var_net=StringVar()


        lbl_month=Label(Frame2,text="Month",font=("times new roman",15),bg="gray").place(x=30,y=30)
        txt_month=Entry(Frame2,textvariable=self.var_month,font=("times new roman",15),bg="lightyellow").place(x=110,y=30,width=130)

        lbl_year=Label(Frame2,text="Year",font=("times new roman",15),bg="gray").place(x=250,y=30)
        txt_year=Entry(Frame2,textvariable=self.var_year,font=("times new roman",15),bg="lightyellow").place(x=350,y=30,width=130)

        lbl_salary=Label(Frame2,text="Salary",font=("times new roman",15),bg="gray").place(x=30,y=80)
        txt_salary=Entry(Frame2,textvariable=self.var_salary,font=("times new roman",15),bg="lightyellow").place(x=110,y=80,width=130)

        lbl_days=Label(Frame2,text="Total Days",font=("times new roman",15),bg="gray").place(x=250,y=80)
        txt_days=Entry(Frame2,textvariable=self.var_days,font=("times new roman",15),bg="lightyellow").place(x=350,y=80,width=130)

        lbl_absent=Label(Frame2,text="Absents",font=("times new roman",15),bg="gray").place(x=30,y=130)
        txt_absent=Entry(Frame2,textvariable=self.var_absent,font=("times new roman",15),bg="lightyellow").place(x=110,y=130,width=130)

        lbl_medical=Label(Frame2,text="Medical",font=("times new roman",15),bg="gray").place(x=250,y=130)
        txt_medical=Entry(Frame2,textvariable=self.var_medical,font=("times new roman",15),bg="lightyellow").place(x=350,y=130,width=130)

        lbl_pf=Label(Frame2,text="PF",font=("times new roman",15),bg="gray").place(x=30,y=180)
        txt_pf=Entry(Frame2,textvariable=self.var_pf,font=("times new roman",15),bg="lightyellow").place(x=110,y=180,width=130)

        lbl_convence=Label(Frame2,text="Convence",font=("times new roman",15),bg="gray").place(x=250,y=180)
        txt_convence=Entry(Frame2,textvariable=self.var_convence,font=("times new roman",15),bg="lightyellow").place(x=350,y=180,width=130)

        lbl_net=Label(Frame2,text="Net Salary",font=("times new roman",15),bg="gray").place(x=200,y=230)
        txt_net=Entry(Frame2,textvariable=self.var_net,font=("times new roman",15),bg="lightgreen").place(x=320,y=230,width=160)

        self.btn_save = Button(Frame2, text="Save", command=self.add, font=("times new roman", 15),bg="gold", fg="black", cursor="hand2")
        self.btn_save.place(x=390, y=280, width=110, height=28)
        self.btn_save.config(state=DISABLED)
        btn_clear=Button(Frame2,text="Clear",command=self.clear,font=("times new roman",15),bg="gold",fg="black",cursor="hand2").place(x=500,y=280,width=110,height=28)
        btn_calculate=Button(Frame2,text="Calculate",command=self.calculate,font=("times new roman",15),bg="orange",fg="black",cursor="hand2").place(x=500,y=230,width=110,height=28)

        #=====salary frame=========
        
        sal_Frame=Frame(Frame3,bd=3,relief=RIDGE)
        sal_Frame.place(x=0,y=40,width=360,height=190)


        lbl_title=Label(Frame3,text="Salary Recipt",font=("Times new roman",20),bg="darkred",fg="white").pack(side=TOP,fill=X)


       
        scrolly=Scrollbar(sal_Frame,orient=VERTICAL)
        self.bill_area=Text(sal_Frame,bg="white",yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT,fill=Y)
        self.bill_area.pack(fill=BOTH,expand=1)
        scrolly.config(command=self.bill_area.yview)
    
        scrolly.pack(side=RIGHT,fill=Y)
        self.btn_print=Button(Frame3,text="Print",command=self.print,font=("times new roman",15),bg="orange",fg="black",cursor="hand2")
        self.btn_print.place(x=380,y=140,width=110,height=28)
        self.btn_print.config(state=DISABLED)

        self.check_connection()
    
        
        if selected_category_id:
            self.var_emp_id.set(selected_category_id)
            self.get_selected_category()
        
    
    def add(self):
            
            con=sqlite3.connect(database=r'ims.db')
            cur=con.cursor()
            
            cur.execute("Update employee set salary=?,month=?,year=?,days=?,absent=?,medical=?,pf=?,convence=?,net=? where eid=?",(
                                                    
                                                   
                                                    self.var_salary.get(),
                                                    self.var_month.get(),
                                                    self.var_year.get(),
                                                    self.var_days.get(),
                                                    self.var_absent.get(),
                                                    self.var_medical.get(),
                                                    self.var_pf.get(),
                                                    self.var_convence.get(),
                                                    self.var_net.get(),
                                                    self.var_emp_id.get(),
                                                    
                                                                                          

                    ))
            con.commit()
            messagebox.showinfo("Success","Employee Salary Updated Successfully",parent=self.root)
                                    
                                        
       
            file_=open(f'salaryfile/'+str(self.var_emp_id.get())+".txt",'w')
            file_.write(self.bill_area.get('1.0',END))
            file_.close()
             

    def get_data(self,ev):
        f=self.EmployeeTable.focus()
        content=(self.EmployeeTable.item(f))
        row=content["values"]
        # print(row)
        self.var_emp_id.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_contact.set(row[4])
        self.var_dob.set(row[5])
        self.var_doj.set(row[6])
        self.txt_address.delete('1.0',END)
        self.txt_address.insert(END,row[9])
        self.var_salary.set(row[10])
   
        self.var_month.set(row[11])
        self.var_year.set(row[12])
        self.var_days.set(row[13])
        self.var_absent.set(row[14])
        self.var_medical.set(row[15])
        self.var_pf.set(row[16])
        self.var_convence.set(row[17])
        self.var_net.set(row[18])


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
                        self.var_contact.set(row[4])
                        self.var_dob.set(row[5])
                        self.var_doj.set(row[6])
                        self.txt_address.delete('1.0',END)
                        self.txt_address.insert(END,row[9])
                        self.var_salary.set(row[10])
                
                        self.var_month.set(row[11])
                        self.var_year.set(row[12])
                        self.var_days.set(row[13])
                        self.var_absent.set(row[14])
                        self.var_medical.set(row[15])
                        self.var_pf.set(row[16])
                        self.var_convence.set(row[17])
                        self.var_net.set(row[18])



            except Exception as ex:
                messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    
    def edit_category(self):
        selected_category_id = self.var_emp_id.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = empsalary(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root) 
        

 

    def calculate(self):
        if self.var_month.get()=='' or self.var_year.get()=='' or self.var_days.get()=='' or self.var_absent.get()=='' or self.var_medical.get()=='' or self.var_pf.get()=='' or self.var_convence.get()=='' or self.var_net.get()=='':
            messagebox.showerror('Error','All Fields are Required')
        else:
            self.var_net.set("Result")
            #35000/21==1752
            per_day=int(self.var_salary.get())/int(self.var_days.get())
            work_day=int(self.var_days.get())-int(self.var_absent.get())
            sal_=per_day*work_day
            deduct=int(self.var_medical.get())+int(self.var_pf.get())
            addition=int(self.var_convence.get())
            net_sal=sal_-deduct+addition
            self.var_net.set(str(round(net_sal,2)))
            #===update reciept===
            new_sample=f'''\t\tSri Comuter Sales\n\tAddress: Karkala, Market Road
-----------------------------------------
Employee ID\t\t: {self.var_emp_id.get()}
Salary of\t\t:  {self.var_month.get()} 
Generated On\t\t:  {str(time.strftime("%d/%m/%Y"))}
-----------------------------------------
Total Days\t\t: {self.var_days.get()} 
Total Present\t\t: {str(int(self.var_days.get())-int(self.var_absent.get()))} 
Total Absents\t\t: {self.var_absent.get()} 
Convence\t\t: Rs.{self.var_convence.get()} 
Medical\t\t: Rs.{self.var_medical.get()} 
PF\t\t: Rs.{self.var_pf.get()} 
Gross Payment\t\t: Rs.{self.var_salary.get()}
Net Salary\t\t: Rs.{self.var_net.get()} 
-----------------------------------------

This is computer generated slip,not
required any signature
'''    

        self.bill_area.delete('1.0',END)
        self.bill_area.insert('1.0',new_sample)
        self.btn_save.config(state=NORMAL)
        self.btn_print.config(state=NORMAL)

    def check_connection(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select * from employee")
            rows=cur.fetchall()
            print(rows)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

    def clear(self):
                self.var_emp_id.set('')
                self.var_name.set('')
                self.var_dob.set('')
                self.var_doj.set('')
                self.var_contact.set('')
                self.var_email.set('') 
                self.var_salary.set('')
                self.txt_address.delete("1.0", END)

                self.var_month.set('')
                self.var_year.set('')
                self.var_salary.set('')
                self.var_days.set('')
                self.var_absent.set('')
                self.var_medical.set('')
                self.var_pf.set('')
                self.var_convence.set('')
                self.var_net.set('')
                self.bill_area.delete('1.0',END)


    def print(self):
         file_=tempfile.mktemp(".txt")
         open(file_,'w').write(self.bill_area.get('1.0',END)) 
         os.startfile(file_,'print')       
 

if __name__=="__main__":
    root=Tk()
    obj=empsalary(root)
    root.mainloop()