from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
import sqlite3
import os
from billing import BillClass
from graphdata import graphdataClass
import time
class IMS:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="light yellow")

       
        # open and resize the image
        img = Image.open("images/d82.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)


        self.im1=Image.open("images/side.png")
        self.im1=self.im1.resize((40,40),Image.ANTIALIAS)
        self.im1=ImageTk.PhotoImage(self.im1)

        self.lbl_im1=Label(self.root,image=self.im1)
        self.lbl_im1.place(x=60,y=280)

        self.im2=Image.open("images/side.png")
        self.im2=self.im2.resize((40,40),Image.ANTIALIAS)
        self.im2=ImageTk.PhotoImage(self.im2)

        self.lbl_im2=Label(self.root,image=self.im2)
        self.lbl_im2.place(x=60,y=370)


        #=======title======
        self.icon_title=PhotoImage(file="images/logo1.png")
        title=Label(self.root,text="Computer Sales and Management",image=self.icon_title,compound=LEFT,font=("times new roman",30,"bold"),bg="#010c48",fg="white",anchor="w",padx=20).place(x=0,y=0,relwidth=1,height=60)


        #=====button logout====
        btn_logout=Button(self.root,text="Logout",command=self.logout,font=("times new roman",15,"bold"),bg="khaki",relief=RAISED).place(x=1130,y=20,height=35,width=100)
        
        #========clock========
        self.lbl_clock=Label(self.root,text="Welcome to Computer Sales and Management\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS",font=("times new roman",15),bg="gold",fg="black",anchor="w")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)

        self.btn_casheir = Button(self.root, text="Customer Billing",command=self.billing,bd=5, bg="#B0F21C", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_casheir.place(x=130, y=270, height=60, width=250)

        self.btn_datav = Button(self.root, text="Data Visualization",command=self.graphdata,bd=5, bg="#B0F21C", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_datav.place(x=130, y=360, height=60, width=250)  

        #=======content========
        title=Label(self.root,text="Employee Dashboard for Cashier",font=("times new roman",35,"bold"),bg="gray",fg="gold").place(x=10,y=108)
        

        #========footer========
        lbl_footer=Label(self.root,text="CSIMS-Computer Sales & Inventory Management System\n For any Technical Issue Call 9611566874",font=("times new roman",12),bg="#010c48",fg="white").pack(side=BOTTOM,fill=X)

        self.update_content()
#===========================================================================
    def update_content(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()


        time_=time.strftime("%I:%M:%S")
        date_=time.strftime("%d-%m-%Y")
        self.lbl_clock.config(text=f"Welcome to xyz Computer Sales and Management\t\t Date: {str(date_)}\t\t Time: {str(time_)}")
        self.lbl_clock.after(200,self.update_content)


    def billing(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=BillClass(self.new_win)

  
    def graphdata(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=graphdataClass(self.new_win)    
    

    
    def logout(self):
        self.root.destroy()
        os.system("python login.py")        


if __name__=="__main__":
    root=Tk()
    obj=IMS(root)
    root.mainloop()



