from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
from tkcalendar import DateEntry
from graphdata import graphdataClass
from datetime import date,timedelta
class productClass:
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

  
        #==product frame==
        self.var_searchby=StringVar() 
        self.var_searchtxt=StringVar()

        self.var_pid=StringVar()      
        self.var_cat=StringVar()
        self.var_sup=StringVar()
        self.cat_list=[]
        self.sup_list=[]
        self.fetch_cat_sup()
        self.var_name=StringVar()
        self.var_wholesale=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_stockin=StringVar()
        self.var_status=StringVar()
        self.var_desc=StringVar()
        

        product_Frame = Frame(self.root, relief=RIDGE, bg="white")
        product_Frame.place(x=400, y=10, width=500, height=630)


        self.phone_image=ImageTk.PhotoImage(file="images/d81.jpg")
        self.lbl_Phone_image=Label(product_Frame,image=self.phone_image,bd=0).place(x=0,y=0)


        title = Label(product_Frame, text="Manage Product Details", font=("times new roman", 15), bg="yellow", fg="blue")
        title.pack(side=TOP, fill=X)

        # ==column1==
        lbl_category = Label(product_Frame, text="Category", font=("times new roman", 15), bg="lightyellow").place(x=30, y=60)
        lbl_supplier = Label(product_Frame, text="Supplier", font=("times new roman", 15), bg="lightyellow").place(x=30, y=110)
        lbl_product = Label(product_Frame, text="Name", font=("times new roman", 15), bg="lightyellow").place(x=30, y=160)
        lbl_wholesale = Label(product_Frame, text="wholesale(Rs)", font=("times new roman", 15), bg="lightyellow").place(x=30, y=210)
        lbl_price = Label(product_Frame, text="Price", font=("times new roman", 15), bg="lightyellow").place(x=30, y=260)
        lbl_qty = Label(product_Frame, text="Quantity", font=("times new roman", 15), bg="lightyellow").place(x=30, y=310)
        lbl_stockin = Label(product_Frame, text="StockIn", font=("times new roman", 15), bg="lightyellow").place(x=30, y=360)
        lbl_status = Label(product_Frame, text="Status", font=("times new roman", 15), bg="lightyellow").place(x=30, y=410)

       #======column2==
        cmb_cat=ttk.Combobox(product_Frame,textvariable=self.var_cat,values=self.cat_list,state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_cat.place(x=200,y=60,width=200)
        cmb_cat.current(0)

        cmb_sup=ttk.Combobox(product_Frame,textvariable=self.var_sup,values=self.sup_list,state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_sup.place(x=200,y=110,width=200)
        cmb_sup.current(0)

        txt_name=Entry(product_Frame,textvariable=self.var_name,font=("goudy old style",15),bg="lightyellow").place(x=200,y=160,width=200)
        txt_wholesale=Entry(product_Frame,textvariable=self.var_wholesale,font=("goudy old style",15),bg="lightyellow").place(x=200,y=210,width=200)
        txt_price=Entry(product_Frame,textvariable=self.var_price,font=("goudy old style",15),bg="lightyellow").place(x=200, y=260, width=200)
        
        

        txt_qty=Entry(product_Frame,textvariable=self.var_qty,font=("goudy old style",15),bg="lightyellow").place(x=200,y=310,width=200)
        txt_stockin=DateEntry(product_Frame,textvariable=self.var_stockin,font=("goudy old style",15),bg="lightyellow",date_pattern="mm-dd-yyyy",maxdate=date.today())
        txt_stockin.place(x=200,y=360,width=200)
      
        cmb_status=ttk.Combobox(product_Frame,textvariable=self.var_status,values=("Active","Inactive"),state='readonly',justify=CENTER,font=("goudy old style",15))
        cmb_status.place(x=200,y=410,width=200)
        cmb_status.current(0)
        
        lbl_desc = Label(product_Frame, text="Product decsription", font=("times new roman", 15), bg="lightyellow").place(x=30, y=460)
        self.txt_desc=Text(product_Frame,font=("times new roman",15),bg="lightyellow")
        self.txt_desc.place(x=200,y=460,width=200,height=80)

        #btn_datav=Button(product_Frame,text="Data Visulaization",command=self.graphdata,font=("times new roman",15),bg="orange",fg="white",cursor="hand2",activebackground="orange",activeforeground="black").place(x=290,y=580,width=200,height=30)

          
    #===button====
        btn_add=Button(product_Frame,text="Add",command=self.add,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=20,y=580,width=100,height=30)
        btn_clear=Button(product_Frame,text="Clear",command=self.clear,font=("times new roman",15),bg="green",fg="white",cursor="hand2").place(x=130,y=580,width=100,height=30)
        

    
    def graphdata(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=graphdataClass(self.new_win)
    #===============================================================================
    def fetch_cat_sup(self):
        self.cat_list.append("Empty")
        self.sup_list.append("Empty")
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            cur.execute("Select name from category")
            cat=cur.fetchall()
            if len(cat)>0:
                del self.cat_list[:]
                self.cat_list.append("Select")
                for i in cat:
                    self.cat_list.append(i[0])
                
            cur.execute("Select name from supplier")
            sup=cur.fetchall()
            if len(sup)>0:
                del self.sup_list[:]
                self.sup_list.append("Select")
                for i in sup:
                    self.sup_list.append(i[0])
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
        


    def add(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()

        error_messages = []  # Store validation error messages

        if not self.validate_price():
            error_messages.append("Invalid price.")

        if not self.validate_wholesale():
            error_messages.append("Invalid wholesale Price.")

        if not self.validate_qty():
            error_messages.append("Invalid Quantity.")

        if self.var_cat.get() == "Select" or self.var_cat.get() == "Empty" or self.var_sup.get() == "select" or self.var_name.get() == "":
            error_messages.append("All fields are required")

        if error_messages:
            messagebox.showerror("Validation Error", "\n".join(error_messages), parent=self.root)
            return

        try:
            cur.execute("Select * from product where name=?", (self.var_name.get(),))
            row = cur.fetchone()
            if row != None:
                messagebox.showerror("Error", "Product already present, try different", parent=self.root)
            else:
                cur.execute("Insert into product (category, supplier, name, wholesale, price, qty, stockin, status, desc) values (?, ?, ?, ?, ?, ?, ?, ?, ?)", (
                    self.var_cat.get(),
                    self.var_sup.get(),
                    self.var_name.get(),
                    self.var_wholesale.get(),
                    self.var_price.get(),
                    self.var_qty.get(),
                    self.var_stockin.get(),
                    self.var_status.get(),
                    self.txt_desc.get('1.0', END),
                ))
                con.commit()
                messagebox.showinfo("Success", "Product Added Successfully", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)


    def validate_price(self):
        price = self.var_price.get()
        if price and not price.isdigit():
            
            return False

        return True


    def validate_wholesale(self):
        wholesale = self.var_wholesale.get()
        if wholesale and not wholesale.isdigit():
            
            return False

        return True


    def validate_qty(self):
        qty = self.var_qty.get()
        if qty and not qty.isdigit():
            
            return False

        return True

    

    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select  *  from product")
            rows=cur.fetchall()
            
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 

    def get_data(self,ev):
        f=self.product_table.focus()
        content=(self.product_table.item(f))
        row=content["values"]
        self.var_pid.set(row[0]),
        self.var_cat.set(row[2]),
        self.var_sup.set(row[1]),
        self.var_name.set(row[3]),
        self.var_wholesale.set(row[4]),
        self.var_price.set(row[5]),
        self.var_qty.set(row[6]),
        self.var_stockin.set(row[7]),
        self.var_status.set(row[8]),
        self.txt_desc.delete('1.0',END)
        self.txt_desc.insert(END,row[9])
        
                                                    

    def update(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            if self.var_pid.get()=="":
                messagebox.showerror("Error","Please select product from list",parent=self.root)
            else:
                cur.execute("Select *  from product where  pid=?",(self.var_pid.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Product ID",parent=self.root)
                else:
                    cur.execute("Update product set category=?,supplier=?,name=?,wholesale=?,price=?,qty=?,stockin=?,status=?,desc=? where pid=?",(
                                                    
                                                    self.var_cat.get(),
                                                    self.var_sup.get(),
                                                    self.var_name.get(),
                                                    self.var_wholesale.get(),
                                                    self.var_price.get(),
                                                    self.var_qty.get(),
                                                    self.var_stockin.get(),
                                                    self.var_status.get(),
                                                    self.txt_desc.get('1.0',END),
                                                    self.var_pid.get(),   
                                                     
                                        

                    ))
                    con.commit()
                    messagebox.showinfo("Success","Product Updated Successfully",parent=self.root)
                    self.show() 
                      
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
                
    def delete(self):  
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_pid.get()=="":
                messagebox.showerror("Error","select product from the list",parent=self.root)
            else:
                cur.execute("Select *  from product where  pid=?",(self.var_pid.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Product",parent=self.root)
                else:
                    op=messagebox.askyesno("Confirm","Do you really want to delete?",parent=self.root)
                    if op==True:
                        cur.execute("delete from product where pid=?",(self.var_pid.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Product Deleted Successfully",parent=self.root)  
                        self.clear()
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    def clear(self):
        self.var_cat.set("Select")
        self.var_sup.set("Select")
        self.var_name.set("")
        self.var_wholesale.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_stockin.set("")
        self.var_status.set("Active")
        self.txt_desc.delete('1.0',END)
        self.var_pid.set("")      
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()



    def search(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.var_searchby.get()=="Select":
                messagebox.showerror("Error","Select Search By option",parent=self.root)
            elif self.var_searchtxt.get()=="":
                messagebox.showerror("Error","Search input should be required",parent=self.root)
            else:

                cur.execute("select  *  from product where "+self.var_searchby.get()+" LIKE '%"+self.var_searchtxt.get()+"%'")
                rows=cur.fetchall()
                if len(rows)!=0:
                    self.product_table.delete(*self.product_table.get_children())
                    for row in rows:
                        self.product_table.insert('',END,values=row)
                else:
                    messagebox.showerror("Error","No record found!!!",parent=self.root)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root) 



if __name__=="__main__":
    root=Tk()
    obj=productClass(root)
    root.mainloop()

