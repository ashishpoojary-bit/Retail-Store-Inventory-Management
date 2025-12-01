from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
from tkcalendar import DateEntry
import time
import tempfile
import os
from datetime import date,timedelta
class viewservicenewClass:
    def __init__(self,root,selected_category_id=""):
        self.root=root
        self.root.geometry("1100x500+160+130")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="WHEAT")
        self.root.focus_force()


           # open and resize the image
        img = Image.open("images/d80.jpg")
       # img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        #========clock========
   
   # cur.execute("CREATE TABLE IF NOT EXISTS service(sid INTEGER PRIMARY KEY AUTOINCREMENT,employee text,category text,pname text,mnumber text,desc text,date text,cname text,ccontact text,caddress text,wardate text,warstatus text,replacepart text,endate text,result text,servicecost text)")
    #con.commit()
    
        #==product frame==
        self.var_searchby=StringVar() 
        self.var_searchtxt=StringVar()

        self.var_sid=StringVar()      

        self.var_pname=StringVar()
        self.var_mnumber=StringVar()
       
        self.var_cname=StringVar()
        self.var_ccontact=StringVar()
        self.var_replacepart=StringVar()
        self.var_endate=StringVar()
        self.var_result=StringVar()
        self.var_servicecost=StringVar()
        self.var_totalcost=StringVar()
        

        product_Frame = Frame(self.root, bd=0, relief=RIDGE, bg="white")
        product_Frame.place(x=250, y=5, width=500, height=630)


        self.phone_image=ImageTk.PhotoImage(file="images/d75cc.jpg")
        self.lbl_Phone_image=Label(product_Frame,image=self.phone_image,bd=0).place(x=0,y=0)



        title = Label(product_Frame, text=" Service Update Details", font=("times new roman", 25), bg="#262626", fg="pink")
        title.pack(side=TOP, fill=X)

        # ==column1==
       
        lbl_product = Label(product_Frame, text="Product Name", font=("times new roman", 15), bg="lightyellow").place(x=30, y=170)
        lbl_price = Label(product_Frame, text="Serial/IMEI No.", font=("times new roman", 15), bg="lightyellow").place(x=30, y=240)
        lbl_name = Label(product_Frame, text="Customer Name", font=("times new roman", 15), bg="lightyellow").place(x=30, y=100)
        lbl_status = Label(product_Frame, text="Replaced Part", font=("times new roman", 15), bg="lightyellow").place(x=30, y=380)
        lbl_status = Label(product_Frame, text="Date Delivred", font=("times new roman", 15), bg="lightyellow").place(x=30, y=310)
        lbl_status = Label(product_Frame, text="Replace Cost ", font=("times new roman", 15), bg="lightyellow").place(x=30, y=450)
        lbl_status = Label(product_Frame, text="Service Cost", font=("times new roman", 15), bg="lightyellow").place(x=30, y=520)
        lbl_status = Label(product_Frame, text="Total", font=("times new roman", 15), bg="lightyellow").place(x=30, y=590)
        

       #======column2==
   

        txt_pname=Entry(product_Frame,textvariable=self.var_pname,font=("goudy old style",15),bg="lightyellow").place(x=200,y=170,width=200)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_mnumber,font=("goudy old style",15),bg="lightyellow").place(x=200, y=240, width=200)
        
       #,employee text,category text,pname text,mnumber text,desc text,date text,cname text,ccontact text,caddress text,wardate text,warstatus text,replacepart text,endate text,result text,servicecost text)")
    #con.commit() 

      
        txt_cname=Entry(product_Frame,textvariable=self.var_cname,font=("goudy old style",15),bg="lightyellow").place(x=200,y=100,width=200)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_replacepart,font=("goudy old style",15),bg="lightyellow").place(x=200, y=380, width=200)
        txt_date=DateEntry(product_Frame,textvariable=self.var_endate,font=("goudy old style",15),bg="lightyellow",date_pattern="mm-dd-yyyy",maxdate=date.today())
        txt_date.place(x=200,y=310,width=200)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_result,font=("goudy old style",15),bg="lightyellow").place(x=200, y=450, width=200)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_servicecost,font=("goudy old style",15),bg="lightyellow").place(x=200, y=520, width=200)
        txt_mnumber=Entry(product_Frame,textvariable=self.var_totalcost,font=("goudy old style",15),bg="wheat").place(x=110, y=590, width=120)


       # cmb_status=ttk.Combobox(product_Frame,textvariable=self.var_status,values=("Active","Inactive"),state='readonly',justify=CENTER,font=("goudy old style",15))
       # cmb_status.place(x=150,y=360,width=200)
        #cmb_status.current(0)

        #btn_datav=Button(self.root,text="Data Visulaization",command=self.graphdata,font=("times new roman",15),bg="orange",fg="white",cursor="hand2",activebackground="orange",activeforeground="black").place(x=482,y=520,width=200,height=40)

          
    #===button====
        btn_update=Button(product_Frame,text="Update",command=self.update,font=("times new roman",15),bg="green",fg="black",cursor="hand2").place(x=360,y=590,width=100,height=30)
        btn_update=Button(product_Frame,text="Calculate",command=self.calculate,font=("times new roman",15),bg="green",fg="black",cursor="hand2").place(x=250,y=590,width=100,height=30)
       # btn_update=Button(product_Frame,text="Update",command=self.update,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=580,y=260,width=100,height=40)
       # btn_delete=Button(product_Frame,text="Delete",command=self.delete,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=580,y=310,width=100,height=40)
       # btn_clear=Button(product_Frame,text="Clear",command=self.clear,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=340,y=360,width=100,height=40)
        

        #====searchFrame=====
        #SearchFrame=LabelFrame(self.root,text="Search Employee",font=("goudy old style",12,"bold"),bd=2,relief=RIDGE,bg="wheat")
        #SearchFrame.place(x=480,y=10,width=600,height=80)

        #===options===
        #cmb_search=ttk.Combobox(SearchFrame,textvariable=self.var_searchby,values=("Select","Category","Supplier","Name"),state='readonly',justify=CENTER,font=("goudy old style",15))
        #cmb_search.place(x=10,y=10,width=180)
        #cmb_search.current(0)

        #txt_search=Entry(SearchFrame,textvariable=self.var_searchtxt,font=("times new roman",15),bg="#A9C849").place(x=200,y=10)
       # btn_search=Button(SearchFrame,text="search",command=self.search,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=410,y=8,width=150,height=30)

        
       
    #================Billing Area=================
        billFrame=Frame(self.root,bd=2,relief=RIDGE,bg='skyblue')
        billFrame.place(x=840,y=70,width=400,height=385)        

        pTitle=Label(billFrame,text="Customer Bill Area",font=("goudy old style",15,"bold"),bg="#262626",fg="yellow").pack(side=TOP,fill=X)
        scrolly=Scrollbar(billFrame,orient=VERTICAL)
        scrolly.pack(side=RIGHT,fill=Y)

        self.txt_bill_area=Text(billFrame,yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH,expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

#================billing button==================
        billMenuFrame=Frame(self.root,bd=1,relief=RIDGE,bg='wheat')
        billMenuFrame.place(x=880,y=460,width=320,height=100)  


        self.print_btn=Button(billMenuFrame,text='Print',command=self.print,font=("goudy old style",13,"bold"),bg="indianred",fg="black",cursor="hand2")      
        self.print_btn.place(x=2,y=30,width=100,height=45)
        self.print_btn.config(state=DISABLED)
        self.clear_all=Button(billMenuFrame,text='Clear All',command=self.clear_all,font=("goudy old style",13,"bold"),bg="gray",fg="black",cursor="hand2")      
        self.clear_all.place(x=110,y=30,width=100,height=45)

        self.generate=Button(billMenuFrame,text='Generate Bill',command=self.generate_bill,font=("goudy old style",13,"bold"),bg="skyblue",fg="black",cursor="hand2")      
        self.generate.place(x=220,y=30,width=95,height=45)

        self.show()
        
        #self.bill_top()
        if selected_category_id:
            self.var_sid.set(selected_category_id)
            self.get_selected_category()

        

    #===============================================================================



    def add(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            if self.var_cname.get()=="":
                messagebox.showerror("Error","All fields are required",parent=self.root)
            else:
                cur.execute("Select *  from service where mnumber=?",(self.var_mnumber.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Product already present,try different",parent=self.root)
                else:
                    cur.execute("Insert into service (employee,category,pname,mnumber,desc,date,cname,ccontact,caddress,wardate,warstatus,replacepart,endate,result,servicecost)values(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",(
                                      
                                        
                                            self.var_pname.get(),
                                            self.var_mnumber.get(),
                                           
                                            self.var_cname.get(),
                                           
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
        
    
    def get_data(self, ev):
        f = self.service_table.focus()
        content = self.service_table.item(f)
        row = content["values"]
        self.var_sid.set(row[0])
        self.var_pname.set(row[3])
        self.var_mnumber.set(row[4])
        self.var_cname.set(row[7])
        self.var_ccontact.set(row[8])
        self.var_replacepart.set(row[12])
        self.var_endate.set(row[13])
        self.var_result.set(row[14])
        self.var_servicecost.set(row[15])
        self.var_totalcost.set(row[16])
                                            


    
    def get_selected_category(self):
        selected_category_id = self.var_sid.get()
        if selected_category_id:
            # Get the category details from the database using the selected_category_id
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM service WHERE sid=?", (selected_category_id,))
                row = cur.fetchone()
                if row is not None:
                    
                    self.var_pname.set(row[3])
                    self.var_mnumber.set(row[4])
                    self.var_cname.set(row[7])
                    self.var_replacepart.set(row[12])
                    self.var_endate.set(row[13])
                    self.var_result.set(row[14])
                    self.var_servicecost.set(row[15])
                    self.var_totalcost.set(row[16])             
                    
            except Exception as ex:
                messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def edit_category(self):
        selected_category_id = self.var_sid.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = viewservicenewClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root)

    
    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select  *  from service")
            rows=cur.fetchall()
          
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 
 
       
                                                    

    def update(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        error_messages = []  # Store validation error messages

        if not self.validate_result():
            error_messages.append("Invalid Part Amount.")

        if not self.validate_servicecost():
            error_messages.append("Invalid Service Amount.")

        if self.var_cname.get() == "Select" or self.var_pname.get() == "" or self.var_mnumber.get() =="" or self.var_replacepart.get()=="" or self.var_servicecost.get()=="" or self.var_result.get()=="":
            error_messages.append("All fields are required")

        if error_messages:
            messagebox.showerror("Validation Error", "\n".join(error_messages), parent=self.root)
            return

        try:
            
                cur.execute("Select *  from service where  sid=?",(self.var_sid.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Service ID",parent=self.root)
                else:
                    cur.execute("Update service set replacepart=?,endate=?,result=?,servicecost=?,totalcost=? where sid=?",(
                                               
                                               self.var_replacepart.get(),
                                               self.var_endate.get(),
                                               self.var_result.get(),
                                               self.var_servicecost.get(),
                                               self.var_totalcost.get(),
                                               self.var_sid.get()
                                                                                   
                                        

                    ))
                    con.commit()
                    messagebox.showinfo("Success","Service Updated Successfully",parent=self.root)
                    self.show() 
                      
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    
    def validate_result(self):
        result = self.var_result.get()
        if result and not result.isdigit():
            
            return False

        return True 

    
    def validate_servicecost(self):
        servicecost = self.var_servicecost.get()
        if servicecost and not servicecost.isdigit():
            
            return False

        return True 
    
   

    def calculate(self):
        if self.var_cname.get() == '' or self.var_replacepart.get() == '' or self.var_cname.get() == '' or self.var_result.get() == '' or self.var_servicecost.get() == '':
            messagebox.showerror('Error', 'All Fields are Required')
        else:
            total_cost = int(self.var_result.get()) + int(self.var_servicecost.get())
            self.var_totalcost.set(total_cost)

    def generate_bill(self):
        if self.var_cname.get()=='' or self.var_replacepart.get()=='' or self.var_cname.get()=='' or self.var_result.get()=='' or self.var_servicecost.get()=='':
            messagebox.showerror("Error",f"Service Details are required",parent=self.root)  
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
Bill No. {str(self.invoice)}\t\t\tDate: {str(time.strftime("%d/%m/%Y"))}
{str("="*40)}
 
 Product Name\t\t\t\t{self.var_pname.get()} 
 Serial/IMEI No.\t\t\t\t{self.var_mnumber.get()}
 Replaced Part\t\t\t\t{self.var_replacepart.get()}
 Replace Amount\t\t\t\tRs.{self.var_result.get()}
 Service Amount\t\t\t\tRs.{self.var_servicecost.get()}
 Total Amount\t\t\t\tRs.{self.var_totalcost.get()}\t\t\t
{str("="*40)}
        '''
        self.txt_bill_area.delete('1.0',END)  
        self.txt_bill_area.insert('1.0',bill_Top_temp)

    def bill_bottom(self):
        bill_bottom_temp=f'''
{str("="*40)}
 Replaced Part\t\t\t\tRs.{self.var_replacepart.get()}
 service Amount\t\t\t\tRs.{self.var_servicecost.get()}\t\t\t
{str("="*40)}\n
        '''  
        self.txt_bill_area.insert(END,bill_bottom_temp)
        


   
    def clear_all(self):
    
        self.var_cname.set('')
        self.var_ccontact.set('')
        self.txt_bill_area.delete('1.0',END)
        self.var_replacepart.set('')
        self.var_endate.set('')
        self.var_result.set('')
        self.var_servicecost.set('')
        self.var_totalcost.set('') 

        self.show()


    def print(self):
         file_=tempfile.mktemp(".txt")
         open(file_,'w').write(self.txt_bill_area.get('1.0',END)) 
         os.startfile(file_,'print')        


   

if __name__=="__main__":
    root=Tk()
    obj=viewservicenewClass(root)
    root.mainloop()

