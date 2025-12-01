from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
from tkcalendar import DateEntry
import time
import tempfile
import os
from datetime import date,timedelta
class serviceClass:
    def __init__(self,root):
        self.root=root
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

        #========clock========

    
        #==product frame==
        self.var_searchby=StringVar() 
        self.var_searchtxt=StringVar()

        self.var_sid=StringVar()      
        self.var_employee=StringVar()      
        self.var_category=StringVar()
        self.employee_list=[]
        self.category_list=[]
        self.fetch_emp_cat()
        self.var_pname=StringVar()
        self.var_mnumber=StringVar()
        self.var_desc=StringVar()
        self.var_date=StringVar()
        self.var_cname=StringVar()
        self.var_ccontact=StringVar()
        self.var_caddress=StringVar()
        self.var_wardate=StringVar()
        self.var_warstatus=StringVar()
        self.var_replacepart=StringVar()
        self.var_endate=StringVar()
        self.var_result=StringVar()
        self.var_servicecost=StringVar()
        
        

        product_Frame = Frame(self.root, bd=3, relief=RIDGE, bg="white")
        product_Frame.place(x=70, y=0, width=600, height=650)


        self.phone_image=ImageTk.PhotoImage(file="images/d81.jpg")
        self.lbl_Phone_image=Label(product_Frame,image=self.phone_image,bd=0).place(x=0,y=0)



        title = Label(product_Frame, text="Manage Product Service Details", font=("times new roman", 15), bg="yellow", fg="blue")
        title.pack(side=TOP, fill=X)

        # ==column1==
        lbl_category = Label(product_Frame, text="Technician", font=("times new roman", 15), bg="lightyellow").place(x=30, y=60)
        lbl_supplier = Label(product_Frame, text="Category", font=("times new roman", 15), bg="lightyellow").place(x=30, y=110)
        lbl_product = Label(product_Frame, text="Product Name", font=("times new roman", 15), bg="lightyellow").place(x=30, y=160)
        lbl_price = Label(product_Frame, text="Serial/IMEI No.", font=("times new roman", 15), bg="lightyellow").place(x=30, y=210)
        lbl_qty = Label(product_Frame, text="Product Fault", font=("times new roman", 15), bg="lightyellow").place(x=30, y=260)
        lbl_date = Label(product_Frame, text="Recived Date", font=("times new roman", 15), bg="lightyellow").place(x=30, y=310)
        lbl_name = Label(product_Frame, text="Customer Name", font=("times new roman", 15), bg="lightyellow").place(x=30, y=360)
        lbl_status = Label(product_Frame, text="Contact", font=("times new roman", 15), bg="lightyellow").place(x=30, y=410)
        lbl_price = Label(product_Frame, text="Address", font=("times new roman", 15), bg="lightyellow").place(x=30, y=460)
        lbl_qty = Label(product_Frame, text="Warrenty", font=("times new roman", 15), bg="lightyellow").place(x=30, y=510)
        lbl_stockin = Label(product_Frame, text="Estimated Price", font=("times new roman", 15), bg="lightyellow").place(x=30, y=560)

        

       #======column2==
        cmb_cat=ttk.Combobox(product_Frame,textvariable=self.var_category,values=self.category_list,state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_cat.place(x=200,y=110,width=200)
        cmb_cat.current(0)

        cmb_emp=ttk.Combobox(product_Frame,textvariable=self.var_employee,values=self.employee_list,state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_emp.place(x=200,y=60,width=200)
        cmb_emp.current(0)

        txt_pname=Entry(product_Frame,textvariable=self.var_pname,font=("goudy old style",15),bg="lightyellow").place(x=200,y=160,width=200)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_mnumber,font=("goudy old style",15),bg="lightyellow").place(x=200, y=210, width=200)
        
       #,employee text,category text,pname text,mnumber text,desc text,date text,cname text,ccontact text,caddress text,wardate text,warstatus text,replacepart text,endate text,result text,servicecost text)")
    #con.commit() 

        txt_desc=Entry(product_Frame,textvariable=self.var_desc,font=("goudy old style",15),bg="lightyellow").place(x=200,y=260,width=200)
        txt_date=DateEntry(product_Frame,textvariable=self.var_date,font=("goudy old style",15),bg="lightyellow",date_pattern="mm-dd-yyyy",maxdate=date.today())
        txt_date.place(x=200,y=310,width=200)
        txt_cname=Entry(product_Frame,textvariable=self.var_cname,font=("goudy old style",15),bg="lightyellow").place(x=200,y=360,width=200)
        txt_ccontact=Entry(product_Frame,textvariable=self.var_ccontact,font=("goudy old style",15),bg="lightyellow").place(x=200, y=410, width=200)
        txt_caddress=Entry(product_Frame,textvariable=self.var_caddress,font=("goudy old style",15),bg="lightyellow").place(x=200, y=460, width=200)
        cmb_search=ttk.Combobox(product_Frame,textvariable=self.var_wardate,values=("Select","Valid","Expire"),state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_search.place(x=200,y=510,width=200)
        cmb_search.current(0)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_warstatus,font=("goudy old style",15),bg="lightyellow").place(x=200, y=560, width=200)
      

       # cmb_status=ttk.Combobox(product_Frame,textvariable=self.var_status,values=("Active","Inactive"),state='readonly',justify=CENTER,font=("goudy old style",15))
       # cmb_status.place(x=150,y=360,width=200)
        #cmb_status.current(0)

        #btn_datav=Button(self.root,text="Data Visulaization",command=self.graphdata,font=("times new roman",15),bg="orange",fg="white",cursor="hand2",activebackground="orange",activeforeground="black").place(x=482,y=520,width=200,height=40)

          
    #===button====
        btn_add=Button(product_Frame,text="Add",command=self.add,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=450,y=550,width=100,height=40)


      
    #================Billing Area=================
        billFrame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        billFrame.place(x=840,y=70,width=400,height=385)        

        pTitle=Label(billFrame,text="Customer Bill Area",font=("goudy old style",10,"bold"),bg="#262626",fg="white").pack(side=TOP,fill=X)
        scrolly=Scrollbar(billFrame,orient=VERTICAL)
        scrolly.pack(side=RIGHT,fill=Y)

        self.txt_bill_area=Text(billFrame,yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH,expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

#================billing button==================
        billMenuFrame=Frame(self.root,bd=1,relief=RIDGE,bg='lightgray')
        billMenuFrame.place(x=880,y=460,width=320,height=120)  


       

        self.print_btn=Button(billMenuFrame,text='Print',command=self.print,font=("goudy old style",13,"bold"),bg="lightgreen",fg="black",cursor="hand2")      
        self.print_btn.place(x=2,y=40,width=100,height=45)
        self.print_btn.config(state=DISABLED)
        self.clear_all=Button(billMenuFrame,text='Clear All',command=self.clear_all,font=("goudy old style",13,"bold"),bg="gray",fg="white",cursor="hand2")      
        self.clear_all.place(x=110,y=40,width=100,height=45)

        self.generate=Button(billMenuFrame,text='Generate Bill',command=self.generate_bill,font=("goudy old style",13,"bold"),bg="#009688",fg="white",cursor="hand2")      
        self.generate.place(x=220,y=40,width=95,height=45)

        self.show()
        
        #self.bill_top()
        
        

    #===============================================================================
    def fetch_emp_cat(self):
        self.employee_list.append("Empty")
        self.category_list.append("Empty")
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            cur.execute("Select name from employee")
            employee=cur.fetchall()
            if len(employee)>0:
                del self.employee_list[:]
                self.employee_list.append("Select")
                for i in employee:
                    self.employee_list.append(i[0])
                
            cur.execute("Select name from category")
            category=cur.fetchall()
            if len(category)>0:
                del self.category_list[:]
                self.category_list.append("Select")
                for i in category:
                    self.category_list.append(i[0])
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
        



    def add(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        error_messages = []  # Store validation error messages

        if not self.validate_name():
            error_messages.append("Invalid name.")

        if not self.validate_warstatus():
            error_messages.append("Invalid Price.")

        if not self.validate_contact():
            error_messages.append("Invalid contact.")

        if self.var_cname.get() == "" or self.var_pname.get() == "" or self.var_ccontact.get()=="" or self.var_caddress.get()=="" or self.var_wardate.get()=="" or self.var_warstatus.get()=="" or self.var_mnumber.get()=="":
            error_messages.append("All fields are required")

        if error_messages:
            messagebox.showerror("Validation Error", "\n".join(error_messages), parent=self.root)
            return

        try:
            
                cur.execute("Select *  from service where sid=?",(self.var_sid.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Product already present,try different",parent=self.root)
                else:
                    cur.execute("Insert into service (employee,category,pname,mnumber,desc,date,cname,ccontact,caddress,wardate,warstatus,replacepart,endate,result,servicecost)values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",(
                                      
                                        
                                            self.var_employee.get(),
                                            self.var_category.get(),
                                            self.var_pname.get(),
                                            self.var_mnumber.get(),
                                            self.var_desc.get(),
                                            self.var_date.get(),
                                            self.var_cname.get(),
                                            self.var_ccontact.get(),
                                            self.var_caddress.get(),
                                            self.var_wardate.get(),
                                            self.var_warstatus.get(),
                                            self.var_replacepart.get(),
                                            self.var_endate.get(),
                                            self.var_result.get(),
                                            self.var_servicecost.get(),
                                            
                                                            
                                                

                    ))
                    con.commit()
                    messagebox.showinfo("Success","Service Details Added Successfully",parent=self.root)
                    self.show()    
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)

    def validate_name(self):
        cname = self.var_cname.get()
        if cname and not cname.isalpha():
            
            return False

        return True 


    def validate_warstatus(self):
        warstatus = self.var_warstatus.get()
        if warstatus and not warstatus.isdigit():
            
            return False

        return True 
     


    def validate_contact(self):
        ccontact = self.var_ccontact.get()
        if ccontact and len(ccontact) != 10:
        
            return False

        return True

    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select  *  from service")
            rows=cur.fetchall()


        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 

    def get_data(self,ev):
                                            f=self.service_table.focus()
                                            content=(self.service_table.item(f))
                                            row=content["values"]
     
                                            self.var_employee.set(row[1]),
                                            self.var_category.set(row[2]),
                                            self.var_pname.set(row[3]),
                                            self.var_mnumber.set(row[4]),
                                            self.var_desc.set(row[5]),
                                            self.var_date.set(row[6]),
                                            self.var_cname.set(row[7]),
                                            self.var_ccontact.set(row[8]),
                                            self.var_caddress.set(row[9]),
                                            self.var_wardate.set(row[10]),
                                            self.var_warstatus.set(row[11]),
                                            self.var_replacepart.set(row[12]),
                                            self.var_endate.set(row[13]),
                                            self.var_result.set(row[14]),
                                            self.var_servicecost.set(row[15]),
                                            
                                                                    
       
                                                    


    
    def generate_bill(self):
        if self.var_cname.get()=='' or self.var_ccontact.get()=='':
            messagebox.showerror("Error",f"Customer Details are required",parent=self.root)  
        else:
            #=====Bill Top========
            self.bill_top()
        
            #=====Bill Bottom=====
            self.bill_bottom() 

            fp=open(f'bill/{str(self.invoice)}.txt','w')
            fp.write(self.txt_bill_area.get('1.0',END))
            fp.close()
            messagebox.showinfo('Saved',"Bill has been generated/Save in Backend",parent=self.root)  
            self.chk_print=1
            self.print_btn.config(state=NORMAL)
            

    def bill_top(self):
        self.invoice=int(time.strftime("%H%M%S"))+int(time.strftime("%d%m%y"))
        bill_Top_temp=f'''
\t\tXYZ-Computer Sales
\tPhone No. 9611566874 , Karkala-576113
{str("="*45)}

Customer Name: {self.var_cname.get()}
Ph no. :{self.var_ccontact.get()}
Bill No. {str(self.invoice)}\t\t\tDate: {str(time.strftime("%d/%m/%Y"))}
{str("="*40)}
 
 Category\t\t\t\t {self.var_category.get()} 
 Product Name\t\t\t\t {self.var_pname.get()} 
 Serial/IMEI No.\t\t\t\t{self.var_mnumber.get()}
 Fault\t\t\t\t{self.var_desc.get()}
 Estimated Amount\t\t\t\tRs.{self.var_warstatus.get()}\t\t\t
{str("="*40)}
        '''
        self.txt_bill_area.delete('1.0',END)  
        self.txt_bill_area.insert('1.0',bill_Top_temp)

    def bill_bottom(self):
        bill_bottom_temp=f'''
{str("="*40)}
 Replaced Part\t\t\t\tRs.{self.var_replacepart.get()}
 Amount\t\t\t\tRs.{self.var_servicecost.get()}\t\t\t
{str("="*40)}\n
        '''  
        self.txt_bill_area.insert(END,bill_bottom_temp)
        


   
    def clear_all(self):
    
                                            self.var_cname.set('')
                                            self.var_ccontact.set('')
                                            self.var_employee.set('')
                                            self.var_category.set('')
                                            self.var_pname.set('')
                                            self.var_mnumber.set('')
                                            self.var_desc.set('')
                                            self.var_date.set('')
                                            self.var_caddress.set('')
                                            self.var_wardate.set('')
                                            self.var_warstatus.set('')
                                            self.var_replacepart.set('')
                                            self.var_endate.set('')
                                            self.var_result.set('')
                                            self.var_servicecost.set('')
                                            self.txt_bill_area.delete('1.0',END)
                                            self.show()

    def print(self):
         file_=tempfile.mktemp(".txt")
         open(file_,'w').write(self.txt_bill_area.get('1.0',END)) 
         os.startfile(file_,'print')        



if __name__=="__main__":
    root=Tk()
    obj=serviceClass(root)
    root.mainloop()

