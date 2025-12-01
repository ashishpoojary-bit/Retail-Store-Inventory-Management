from tkinter import*
import tkinter as tk
from tkinter import ttk
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from employee import employeeClass
from newsupplier import newsupplierClass
from category import categoryClass
from product import productClass
from service import serviceClass
from viewsalary import viewsalaryClass
from sales import salesClass
from view import viewClass
from view2 import view2Class
from view3 import view3Class
from view4 import view4Class
from viewservice1 import viewservice1Class
from graphdata import graphdataClass
from outstock import outstockClass
from message import User1Window
import sqlite3
import os
import time
from tkinter import messagebox
#from ttkthemes import themed_tk as tk
#from ttkthemes import ThemedStyle
class IMS:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="light yellow")
        

        # open and resize the image
        img = Image.open("images/d41.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        
        #=======title======
        self.icon_title=PhotoImage(file="images/logo1.png")
        title=Label(self.root,text="Sri Computer Sales",image=self.icon_title,compound=LEFT,font=("times new roman",30,"bold"),bg="#010c48",fg="white",anchor="w",padx=20).place(x=0,y=0,relwidth=1,height=60)


        #=====button logout====
        btn_logout=Button(self.root,text="Logout",command=self.logout,font=("times new roman",15,"bold"),bg="khaki",relief=RAISED).place(x=1130,y=20,height=35,width=100)
        
        #========clock========
        self.lbl_clock=Label(self.root,text="Welcome to Computer Emporium\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS",font=("times new roman",15),bg="green",fg="white",anchor="w")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)

        #========left menu=====
        self.MenuLogo=Image.open("images/downmenu.png")
        self.MenuLogo=self.MenuLogo.resize((150,150),Image.ANTIALIAS)
        self.MenuLogo=ImageTk.PhotoImage(self.MenuLogo)

        LeftMenu=Frame(self.root,bd=2,relief=RIDGE,bg="white")
        LeftMenu.place(x=0,y=102,width=200,height=565)

        lbl_menuLogo=Label(LeftMenu,image=self.MenuLogo)
        lbl_menuLogo.pack(side=TOP,fill=X)

        self.icon_side=PhotoImage(file="images/side.png")


        lbl_menu=Label(LeftMenu,text="Menu",font=("times new roman",20),bg="skyblue").pack(side=TOP,fill=X)     

        
        
        btn_employee=Button(LeftMenu,text="Employee",command=self.employee,image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman",20,"bold"),bg="khaki",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_supplier=Button(LeftMenu,text="Supplier",command=self.newsupplier,image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman",20,"bold"),bg="khaki",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_category=Button(LeftMenu,text="Category",command=self.category,image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman",20,"bold"),bg="khaki",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_product=Button(LeftMenu,text="Product",command=self.product,image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman",20,"bold"),bg="khaki",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_graph=Button(LeftMenu,text="Salary",command=self.viewsalary,image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman",20,"bold"),bg="khaki",bd=3,cursor="hand2").pack(side=TOP,fill=X)
        btn_sales=Button(LeftMenu,text="Sales Bill",command=self.sales,image=self.icon_side,compound=LEFT,padx=5,anchor="w",font=("times new roman",20,"bold"),bg="khaki",bd=3,cursor="hand2").pack(side=TOP,fill=X)

        #=======content=======
        title=Label(self.root,text="Admin Dashboard",font=("times new roman",35,"bold"),bg="white",fg="gray").place(x=250,y=108)


        self.lbl_employee=Label(self.root,text="Total Employee\n[ 0 ]",bd=5,relief=RIDGE,bg="lightseagreen",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_employee.place(x=250,y=180,height=150,width=300)
        self.lbl_supplier=Label(self.root,text="Total Supplier\n[ 0 ]",bd=5,relief=RIDGE,bg="lightseagreen",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_supplier.place(x=600,y=180,height=150,width=300)

        self.lbl_category=Label(self.root,text="Total Computer Category\n[ 0 ]",bd=5,relief=RIDGE,bg="lightseagreen",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_category.place(x=950,y=180,height=150,width=300)

        self.lbl_product=Label(self.root,text="Total Computer Product\n[ 0 ]",bd=5,relief=RIDGE,bg="lightseagreen",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_product.place(x=250,y=420,height=150,width=300)

        self.lbl_sales=Label(self.root,text="Total Computer Sales\n[ 0 ]",bd=5,relief=RIDGE,bg="lightseagreen",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_sales.place(x=950,y=420,height=150,width=300)

        self.lbl_service=Label(self.root,text="Total Computer Services\n[ 0 ]",bd=5,relief=RIDGE,bg="lightseagreen",fg="white",font=("goudy old style",20,"bold"))
        self.lbl_service.place(x=600,y=420,height=150,width=300)


        self.btn_employee = Button(self.root, text="View",command=self.view,bd=5,bg="lightgreen", fg="BLACK", font=("goudy old style", 15, "bold"))
        self.btn_employee.place(x=327, y=340, height=30, width=150)

        self.btn_supplier = Button(self.root, text="View",command=self.view2,bd=5, bg="lightgreen", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_supplier.place(x=682, y=340, height=30, width=150)

        self.btn_category = Button(self.root, text="View",command=self.view3,bd=5, bg="lightgreen", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_category.place(x=1030, y=340, height=30, width=150)

        self.btn_product = Button(self.root, text="View",command=self.view4,bd=5,bg="lightgreen", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_product.place(x=327, y=580, height=30, width=150)

        #self.btn_sales = Button(self.root, text="View", bd=5, bg="lightgreen", fg="black", font=("goudy old style", 15, "bold"))
        #self.btn_sales.place(x=682, y=580, height=30, width=150)

        self.btn_service = Button(self.root, text="View",command=self.viewservice1,bd=5, bg="lightgreen", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_service.place(x=682, y=580, height=30, width=150)

        self.btn_out = Button(self.root, text="Out Of Stock",command=self.outstock,bd=5, bg="gray", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_out.place(x=1030, y=120, height=30, width=150)

        #self.btn_message = Button(self.root, text="Send Text",command=self.message,bd=5, bg="gray", fg="black", font=("goudy old style", 15, "bold"))
        #self.btn_message.place(x=800, y=120, height=30, width=150)


        #========footer========
        lbl_footer=Label(self.root,text="CSIMS-Computer Sales & Inventory Management System\n For any Technical Issue Call 9611566874",font=("times new roman",12),bg="#010c48",fg="white").pack(side=BOTTOM,fill=X)

        self.update_content()
#===========================================================================

   
    def employee(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=employeeClass(self.new_win)

    def newsupplier(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=newsupplierClass(self.new_win)

    def category(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=categoryClass(self.new_win)
    
    def product(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=productClass(self.new_win)


    def sales(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=salesClass(self.new_win)    

    def service(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=serviceClass(self.new_win)    


    def outstock(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=outstockClass(self.new_win)    

    def message(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=User1Window(self.new_win)    


    def view(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=viewClass(self.new_win)


    def view2(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=view2Class(self.new_win)   


    def view3(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=view3Class(self.new_win)

    def view4(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=view4Class(self.new_win)    

    def viewservice1(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=viewservice1Class(self.new_win) 

    def viewsalary(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=viewsalaryClass(self.new_win)    
    

    def graphdata(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=graphdataClass(self.new_win)    

    
    def logout(self):
        self.root.destroy()
        os.system("python login.py")  

    def update_content(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            cur.execute("select * from employee")
            employee=cur.fetchall()
            self.lbl_employee.config(text=f"Total Employee\n[ {str(len(employee))} ]")

            cur.execute("select * from supplier")
            supplier=cur.fetchall()
            self.lbl_supplier.config(text=f"Total Supplier\n[ {str(len(supplier))} ]")

            cur.execute("select * from category")
            category=cur.fetchall()
            self.lbl_category.config(text=f"Total Computer Category\n[ {str(len(category))} ]")

            cur.execute("select * from product")
            product=cur.fetchall()
            self.lbl_product.config(text=f"Total Computer Product\n[ {str(len(product))} ]")

            cur.execute("select * from service")
            service=cur.fetchall()
            self.lbl_service.config(text=f"Total Computer Services\n[ {str(len(service))} ]")



            bill=len(os.listdir('bill'))
            self.lbl_sales.config(text=f'Total Sales[{str(bill)}]')
            time_=time.strftime("%I:%M:%S")
            date_=time.strftime("%d-%m-%Y")
            self.lbl_clock.config(text=f"Welcome to xyz Computer Sales and Management\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
            self.lbl_clock.after(200,self.update_content)

        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)
        

if __name__=="__main__":
    root = tk.ThemedTk()
    root.get_themes()
    root.set_theme("clearlooks")
    obj=IMS(root)
    root.mainloop()



