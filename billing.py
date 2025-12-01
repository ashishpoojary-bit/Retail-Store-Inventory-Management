from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
import time
import os
import tempfile
from ttkthemes import themed_tk as tk
from ttkthemes import ThemedStyle
class BillClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="lightyellow")
        self.cart_list=[]
        self.chk_print=0

        # open and resize the image
        # img = Image.open("images/d41.jpg")
        # img = img.resize((1400, 1000), Image.ANTIALIAS)
        # self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
       # lbl_bg = Label(self.root, image=self.bg)
       # lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)


        #=======title======
        self.icon_title=PhotoImage(file="images/logo1.png")
        title=Label(self.root,text="Sri Computer Sales",image=self.icon_title,compound=LEFT,font=("times new roman",30,"bold"),bg="#010c48",fg="white",anchor="w",padx=20).place(x=0,y=0,relwidth=1,height=60)

         #=====button logout====
        #btn_logout=Button(self.root,text="Logout",font=("times new roman",15,"bold"),bg="khaki",relief=RAISED).place(x=1130,y=20,height=30,width=100)
        
        #========clock========
        self.lbl_clock=Label(self.root,text="Welcome to Computer Emporium\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS",font=("times new roman",15),bg="gray",fg="black",anchor="w")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)


        #======Product Frame=====
        ProductFrame1=Frame(self.root,bd=4,relief=RIDGE,bg="white")
        ProductFrame1.place(x=6,y=110,width=410,height=550)

        pTitle=Label(ProductFrame1,text="All Products",font=("goudy old style",20,"bold"),bg="#262626",fg="white").pack(side=TOP,fill=X)

        #===product search frame=====
        self.var_search=StringVar()
        ProductFrame2=Frame(ProductFrame1,bd=2,relief=RIDGE,bg="white")
        ProductFrame2.place(x=2,y=42,width=398,height=90)

        self.phone1_image=ImageTk.PhotoImage(file="images/d75.jpg")
        self.lbl_Phone1_image=Label(ProductFrame2,image=self.phone1_image,bd=0).place(x=0,y=0)



        lbl_search=Label(ProductFrame2,text="Search Product | By Name ",font=("times new roman",15,"bold"),bg="white",fg="green").place(x=2,y=5)
        lbl_search=Label(ProductFrame2,text="Product Name",font=("times new roman",15,"bold"),bg="white").place(x=2,y=45)
        lbl_search=Entry(ProductFrame2,textvariable=self.var_search,font=("times new roman",15,"bold"),bg="lightyellow").place(x=130,y=47,width=150,height=22)
        btn_search=Button(ProductFrame2,text="Search",command=self.search,font=("goudy old style",15),bg="#2196f3",fg="white",cursor="hand2").place(x=285,y=45,width=100,height=25)
        btn_show_all=Button(ProductFrame2,text="Show All",command=self.show,font=("goudy old style",15),bg="#083531",fg="white",cursor="hand2").place(x=285,y=10,width=100,height=25)

          
        ProductFrame3=Frame(ProductFrame1,bd=3,relief=RIDGE,bg="skyblue")
        ProductFrame3.place(x=2,y=140,width=398,height=385)

        scrolly=Scrollbar(ProductFrame3,orient=VERTICAL)
        scrollx=Scrollbar(ProductFrame3,orient=HORIZONTAL)

        self.product_Table=ttk.Treeview(ProductFrame3,columns=("pid","name","price","qty","status"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.product_Table.xview)
        scrolly.config(command=self.product_Table.yview)


        self.product_Table.heading("pid",text="PID")
        self.product_Table.heading("name",text="Name")
        self.product_Table.heading("price",text="Price")
        self.product_Table.heading("qty",text="QTY")
        self.product_Table.heading("status",text="Status")

        self.product_Table["show"]="headings"

        self.product_Table.column("pid",width=40)
        self.product_Table.column("name",width=100)
        self.product_Table.column("price",width=100)
        self.product_Table.column("qty",width=40)
        self.product_Table.column("status",width=90)
        self.product_Table.pack(fill=BOTH,expand=1)
        self.product_Table.bind("<ButtonRelease-1>",self.get_data)

        lbl_note=Label(ProductFrame3,text="Note:'Enter 0 Quantity to remove product from the Cart'",font=("goudy old style",10),bg="white",fg="red").pack(side=BOTTOM,fill=X)

       #=======Customer Frame======
        self.var_cname=StringVar()
        self.var_contact=StringVar()                                                                                                                                      
        CustomerFrame=Frame(self.root,bd=4,relief=RIDGE,bg="white")
        CustomerFrame.place(x=420,y=110,width=450,height=120)

        
        self.phone2_image=ImageTk.PhotoImage(file="images/d75.jpg")
        self.lbl_Phone2_image=Label(CustomerFrame,image=self.phone2_image,bd=0).place(x=0,y=0)


        cTitle=Label(CustomerFrame,text="Customer Details",font=("goudy old style",15),bg="lightgray",fg="black").pack(side=TOP,fill=X)
        

        lbl_name = Label(CustomerFrame, text="Name", font=("times new roman", 15), bg="white")
        lbl_name.place(x=5, y=35)
        entry_name = Entry(CustomerFrame, textvariable=self.var_cname, font=("times new roman", 15, "bold"), bg="lightyellow")
        entry_name.place(x=80, y=32, width=180)
        entry_name.config(validate="key", validatecommand=(entry_name.register(self.validate_name), "%P"))

        lbl_contact = Label(CustomerFrame, text="Contact No.", font=("times new roman", 15), bg="white")
        lbl_contact.place(x=5, y=75)
        entry_contact = Entry(CustomerFrame, textvariable=self.var_contact, font=("times new roman", 15, "bold"), bg="lightyellow")
        entry_contact.place(x=120, y=75, width=140)
        entry_contact.config(validate="key", validatecommand=(entry_contact.register(self.validate_contact), "%P"))

        #=====cal cart frame====
        Cal_Cart_Frame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        Cal_Cart_Frame.place(x=420,y=235,width=450,height=240)


       
        #======cart frame==== 
        cart_Frame=Frame(Cal_Cart_Frame,bd=5,relief=FLAT,bg="skyblue")
        cart_Frame.place(x=10,y=10,width=430,height=220)
        self.cartTitle=Label(cart_Frame,text="Cart",font=("goudy old style",15),bg="lightgray",fg="black")
        self.cartTitle.pack(side=TOP,fill=X)
        
        scrolly=Scrollbar(cart_Frame,orient=VERTICAL)
        scrollx=Scrollbar(cart_Frame,orient=HORIZONTAL)

        self.CartTable=ttk.Treeview(cart_Frame,columns=("pid","name","price","qty"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.CartTable.xview)
        scrolly.config(command=self.CartTable.yview)


        self.CartTable.heading("pid",text="PID")
        self.CartTable.heading("name",text="NAME")
        self.CartTable.heading("price",text="Price")
        self.CartTable.heading("qty",text="QTY")

        self.CartTable["show"]="headings"

        self.CartTable.column("pid",width=40)
        self.CartTable.column("name",width=90)
        self.CartTable.column("price",width=90)
        self.CartTable.column("qty",width=40)
        self.CartTable.pack(fill=BOTH,expand=1)
        self.CartTable.bind("<ButtonRelease-1>",self.get_data_cart)

        #=====add cart widget frame========
        self.var_pid=StringVar()
        self.var_pname=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_stock=StringVar()

        Add_CartWidgetFrame=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        Add_CartWidgetFrame.place(x=420,y=480,width=450,height=160)

        self.phone3_image=ImageTk.PhotoImage(file="images/d75.jpg")
        self.lbl_Phone3_image=Label(Add_CartWidgetFrame,image=self.phone3_image,bd=0).place(x=0,y=0)


        lbl_p_name=Label(Add_CartWidgetFrame,text="Product Name",font=("times new roman",15),bg="white").place(x=5,y=5)
        txt_p_name=Entry(Add_CartWidgetFrame,textvariable=self.var_pname,font=("times new roman",15),bg="lightyellow",state="readonly").place(x=5,y=35,width=190,height=22)

        lbl_p_price=Label(Add_CartWidgetFrame,text="Price Per Qty",font=("times new roman",15),bg="white").place(x=230,y=5)
        txt_p_price=Entry(Add_CartWidgetFrame,textvariable=self.var_price,font=("times new roman",15),bg="lightyellow",state="readonly").place(x=230,y=35,width=150,height=22)

        
        lbl_p_qty=Label(Add_CartWidgetFrame,text="Quantity",font=("times new roman",15),bg="white").place(x=229,y=65)
        txt_p_qty=Entry(Add_CartWidgetFrame,textvariable=self.var_qty,font=("times new roman",15),bg="lightgray",).place(x=230,y=95,width=120,height=22)

        
        self.lbl_inStock=Label(Add_CartWidgetFrame,text="In Stock",font=("times new roman",15),bg="white")
        self.lbl_inStock.place(x=5,y=75)

        btn_clear_cart=Button(Add_CartWidgetFrame,text="Clear",command=self.clear_cart,font=("times new roman",15,"bold"),bg="gray",cursor="hand2").place(x=5,y=120,width=90,height=30)

        btn_add_cart=Button(Add_CartWidgetFrame,text="Add | Update Cart",command=self.add_update_cart,font=("times new roman",15,"bold"),bg="indianred",cursor="hand2").place(x=225,y=120,width=180,height=30)

#================Billing Area=================
        billFrame=Frame(self.root,bd=2,relief=RIDGE,bg='white')
        billFrame.place(x=873,y=110,width=400,height=385)        

        pTitle=Label(billFrame,text="Customer Bill Area",font=("goudy old style",10,"bold"),bg="lightgreen",fg="black").pack(side=TOP,fill=X)
        scrolly=Scrollbar(billFrame,orient=VERTICAL)
        scrolly.pack(side=RIGHT,fill=Y)

        self.txt_bill_area=Text(billFrame,yscrollcommand=scrolly.set)
        self.txt_bill_area.pack(fill=BOTH,expand=1)
        scrolly.config(command=self.txt_bill_area.yview)

#================billing button==================
        billMenuFrame=Frame(self.root,relief=RIDGE,bg='lightyellow')
        billMenuFrame.place(x=923,y=510,width=320,height=120)  


        self.lbl_amnt=Label(billMenuFrame,text='Bill Amonut\n[0]',font=("goudy old style",13,"bold"),bg="wheat",fg="black")      
        self.lbl_amnt.place(x=2,y=5,width=100,height=60)



        # Inside the __init__ method, after creating the lbl_discount label


       # Inside the __init__ method, after creating the lbl_discount label
        discount_values = [0,5,10, 20, 30, 40, 50]
        self.var_discount = StringVar()
        self.var_discount.set(discount_values[0])  # Set the default discount value

        # Create the drop-down button
        self.discount_button = Label(billMenuFrame, text='Discount(%)', font=("goudy old style", 15, "bold"), bg="lightblue", fg="black")
        self.discount_button.place(x=110, y=5, width=100, height=30)

        # Create the drop-down menu using OptionMenu
        self.discount_menu = ttk.OptionMenu(billMenuFrame, self.var_discount, self.var_discount.get(), *discount_values)
        self.discount_menu.configure(style='Custom.TMenubutton')  # Apply the custom style
        self.discount_menu.place_configure(x=110, y=30, width=100, height=35)  # Adjust the position of the dropdown menu as needed

        # Define a custom style for the OptionMenu
        s = ttk.Style()
        s.configure('Custom.TMenubutton',font=("goudy old style", 20, "bold"),foreground='red')  # Change the foreground color to red

        def toggle_discount_menu(event):
            self.discount_menu.place_forget()
            self.discount_menu.place(x=110, y=30, width=100)  # Adjust the position of the dropdown menu as needed
            self.bill_updates()  # Update the net pay amount

        # Bind the drop-down button to toggle the menu
        self.discount_button.bind("<Button-1>", toggle_discount_menu)


        self.lbl_net_pay=Label(billMenuFrame,text='Net Pay\n[0]',font=("goudy old style",13,"bold"),bg="#607d8b",fg="white")      
        self.lbl_net_pay.place(x=220,y=5,width=95,height=60)

        self.print=Button(billMenuFrame,text='Print',command=self.print_bill,font=("goudy old style",13,"bold"),bg="green",fg="black",cursor="hand2")      
        self.print.place(x=2,y=70,width=100,height=45)

        self.clear_all=Button(billMenuFrame,text='Clear All',command=self.clear_all,font=("goudy old style",13,"bold"),bg="gray",fg="white",cursor="hand2")      
        self.clear_all.place(x=110,y=70,width=100,height=45)

        self.generate=Button(billMenuFrame,text='Generate Bill',command=self.generate_bill,font=("goudy old style",13,"bold"),bg="#009688",fg="white",cursor="hand2")      
        self.generate.place(x=220,y=70,width=95,height=45)

        self.show()
        
        #self.bill_top()
        self.update_date_time()
        
#=================================All Function============


    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select pid,name,price,qty,status from product where status='Active'")
            rows=cur.fetchall()
            self.product_Table.delete(*self.product_Table.get_children())
            for row in rows:
                self.product_Table.insert('',END,values=row)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 


    def search(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            
            if self.var_search.get()=="":
                messagebox.showerror("Error","Search input should be required",parent=self.root)
            else:

                cur.execute("select pid,name,price,qty,status from product where name LIKE '%"+self.var_search.get()+"%' and status='Active'")
                rows=cur.fetchall()
                if len(rows)!=0:
                    self.product_Table.delete(*self.product_Table.get_children())
                    for row in rows:
                        self.product_Table.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 


    def get_data(self,ev):
        f=self.product_Table.focus()
        content=(self.product_Table.item(f))
        row=content['values'] 
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.lbl_inStock.config(text=f"In Stock [{str(row[3])}]")
        self.var_stock.set(row[3])
        self.var_qty.set('1')


    def get_data_cart(self,ev):
        f=self.CartTable.focus()
        content=(self.CartTable.item(f))
        row=content['values'] 
        self.var_pid.set(row[0])
        self.var_pname.set(row[1])
        self.var_price.set(row[2])
        self.var_qty.set(row[3])
        self.lbl_inStock.config(text=f"In Stock [{str(row[4])}]")
        self.var_stock.set(row[4])

    def add_update_cart(self):
        if self.var_pid.get()=='':
            messagebox.showerror('Error',"Please Select product from the list",parent=self.root) 
        elif self.var_qty.get()=='':
            messagebox.showerror('Error',"Quantity is Required",parent=self.root)
        elif int(self.var_qty.get())>int(self.var_stock.get()):
            messagebox.showerror('Error',"Invalid Quantity",parent=self.root)    
        else:    
            
            #price_cal=int(self.var_qty.get())*float(self.var_price.get())
            #price_cal=float(price_cal)
            price_cal=self.var_price.get()
            cart_data=[self.var_pid.get(),self.var_pname.get(),price_cal,self.var_qty.get(),self.var_stock.get()]
            
            #======update cart ======
            present='no'
            index_=-1
            for row in self.cart_list:
                if self.var_pid.get()==row[0]:
                    present='yes'
                    break
                index_+=1
            if present=='yes':
                op=messagebox.askyesno('Confirm',"product already present\nDo you want to Update| Remove from the Cart List",parent=self.root)
                if op==True:
                    if self.var_qty.get()=="0":
                        self.cart_list.pop(index_)
                    else:
                        #self.cart_list[index_][2]=price_cal  #price
                        self.cart_list[index_][3]=self.var_qty.get()

            else:                
                 self.cart_list.append(cart_data)
            self.show_cart()
            self.bill_updates()


    def validate_name(self, input_text):
        if input_text.isalpha() or input_text == "":
            return True
        else:
            messagebox.showerror("Invalid Input", "Please enter only alphabetic characters.")
            return False
        
    def validate_contact(self, input_text):
        if input_text.isdigit() and len(input_text) == 10 or input_text == "":
            return True
        else:
            messagebox.showerror("Invalid Input", "Please enter a 10-digit numeric contact number.")
            return False

    def bill_updates(self):
        self.bill_amt = 0
        self.net_pay = 0
        discount = int(self.var_discount.get())  # Get the selected discount percentage
        for row in self.cart_list:
            self.bill_amt = self.bill_amt + (float(row[2]) * int(row[3]))
        self.discount = (self.bill_amt * discount) / 100  # Calculate the discount
        self.net_pay = self.bill_amt - self.discount
        self.lbl_amnt.config(text=f'Bill Amt\n[{str(self.bill_amt)}]')
        self.lbl_net_pay.config(text=f'Discount\n[{str(discount)}%]')
        self.lbl_net_pay.config(text=f'Net Pay\n[{str(self.net_pay)}]')

    def show_cart(self):
        try:
            self.CartTable.delete(*self.CartTable.get_children())
            for row in self.cart_list:
                self.CartTable.insert('',END,values=row)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    def generate_bill(self):
        if self.var_cname.get()=='' or self.var_contact.get()=='':
            messagebox.showerror("Error",f"Customer Details are required",parent=self.root)
        elif len(self.cart_list)==0: 
            messagebox.showerror("Error","Please Add Product to the Cart!!!",parent=self.root)   
        else:
            #=====Bill Top========
            self.bill_top()
            #=====Bill Middle=====
            self.bill_middle()
            #=====Bill Bottom=====
            self.bill_bottom() 

            fp=open(f'bill/{str(self.invoice)}.txt','w')
            fp.write(self.txt_bill_area.get('1.0',END))
            fp.close()
            messagebox.showinfo('Saved',"Bill has been generated/Save in Backend",parent=self.root)  
            self.chk_print=1



    def bill_top(self):
        self.invoice=int(time.strftime("%H%M%S"))+int(time.strftime("%d%m%y"))
        bill_Top_temp=f'''
\t\tXYZ-Computer Sales
\tPhone No. 9611566874 , Karkala-576113
{str("="*45)}

Customer Name: {self.var_cname.get()}
Ph no. :{self.var_contact.get()}
Bill No. {str(self.invoice)}\t\t\tDate: {str(time.strftime("%d/%m/%Y"))}
{str("="*40)}
 Product Name\t\t\tQTY\tPrice
{str("="*40)}
        '''
        self.txt_bill_area.delete('1.0',END)  
        self.txt_bill_area.insert('1.0',bill_Top_temp)

    def bill_bottom(self):
        bill_bottom_temp=f'''
{str("="*40)}
 Bill Amount\t\t\t\tRs.{self.bill_amt}
 Discount\t\t\t\tRs.{self.discount}
 Net Pay\t\t\t\tRs.{self.net_pay}\t\t\t
{str("="*40)}\n
        '''  
        self.txt_bill_area.insert(END,bill_bottom_temp)

    def bill_middle(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
           
            for row in self.cart_list:
               
                pid=row[0]
                name=row[1]
                qty=int(row[4])-int(row[3])
                if int(row[3])==int(row[4]):
                    status='Inactive'
                if int(row[3])!=int(row[4]):
                    status='Active'    

                price=float(row[2])*int(row[3])
                price=str(price) 
                self.txt_bill_area.insert(END,"\n"+name+"\t\t\t"+row[3]+"\tRs."+price)
                #=====update quantity in product table====
                cur.execute('Update product set qty=?,status=? where pid=?',(
                    qty,
                    status,
                    pid    
                ))
                con.commit() 
            con.close()
            self.show()

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    def clear_cart(self):
        self.var_pid.set('')
        self.var_pname.set('')
        self.var_price.set('')
        self.var_qty.set('')
        self.lbl_inStock.config(text=f"In Stock")
        self.var_stock.set('')

    def clear_all(self):
        del self.cart_list[:]
        self.var_cname.set('')
        self.var_contact.set('')
        self.txt_bill_area.delete('1.0',END)
        self.cartTitle.config(text=f"Cart \t Total Product:[0]")
        self.var_search.set('')
        self.clear_cart()
        self.show()
        self.show_cart()


    def update_date_time(self):
          time_=time.strftime("%I:%M:%S")
          date_=time.strftime("%d-%m-%Y")
          self.lbl_clock.config(text=f"Welcome to xyz Computer Sales and Management\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
          self.lbl_clock.after(200,self.update_date_time)
            
    def print_bill(self):
        if  self.chk_print==1:
            messagebox.showinfo('Print',"Please wait while printing",parent=self.root)
            new_file=tempfile.mktemp('.txt')
            open(new_file,'w').write(self.txt_bill_area.get('1.0',END))
            os.startfile(new_file,'print')
        else:
            messagebox.showerror('Print',"Please generate bill, to print the receipt",parent=self.root)        


    
if __name__=="__main__":
    root = tk.ThemedTk()
    root.get_themes()
    root.set_theme("yaru")
    obj=BillClass(root)
    root.mainloop()