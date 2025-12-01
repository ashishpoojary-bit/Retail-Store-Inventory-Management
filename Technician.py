from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
import sqlite3
import os
from billing import BillClass
from service import serviceClass
from viewservice import viewserviceClass
import time
from ttkthemes import themed_tk as tk
from ttkthemes import ThemedStyle
class technician:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title("Sri computer Sales")
        self.root.config(bg="light yellow")

       
        # open and resize the image
        img = Image.open("images/d60.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)



        self.im2=Image.open("images/side.png")
        self.im2=self.im2.resize((40,40),Image.ANTIALIAS)
        self.im2=ImageTk.PhotoImage(self.im2)

        self.lbl_im2=Label(self.root,image=self.im2)
        self.lbl_im2.place(x=60,y=310)

        self.im3=Image.open("images/side.png")
        self.im3=self.im3.resize((40,40),Image.ANTIALIAS)
        self.im3=ImageTk.PhotoImage(self.im3)

        self.lbl_im3=Label(self.root,image=self.im3)
        self.lbl_im3.place(x=60,y=400)



        #=======title======
        self.icon_title=PhotoImage(file="images/logo1.png")
        title=Label(self.root,text="Sri Computer Sales",image=self.icon_title,compound=LEFT,font=("times new roman",30,"bold"),bg="#010c48",fg="white",anchor="w",padx=20).place(x=0,y=0,relwidth=1,height=60)


        #=====button logout====
        btn_logout=Button(self.root,text="Logout",command=self.logout,font=("times new roman",15,"bold"),bg="khaki",relief=RAISED).place(x=1130,y=20,height=35,width=100)
        
        #========clock========
        self.lbl_clock=Label(self.root,text="Welcome to Computer Sales and Management\t\t Date: DD-MM-YYYY\t\t Time: HH:MM:SS",font=("times new roman",15),bg="gold",fg="black",anchor="w")
        self.lbl_clock.place(x=0,y=70,relwidth=1,height=30)

        self.btn_ser= Button(self.root, text="Computer Service",bd=5,command=self.service,bg="#B0F21C", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_ser.place(x=130, y=300, height=60, width=250)

        self.btn_pro= Button(self.root, text="Update Service",bd=5,command=self.viewservice,bg="#B0F21C", fg="black", font=("goudy old style", 15, "bold"))
        self.btn_pro.place(x=130, y=390, height=60, width=250)

        

        #=======content========
        title=Label(self.root,text="Employee Dashboard...",font=("times new roman",35,"bold"),bg="gray",fg="skyblue").place(x=10,y=108)
        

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


   
    def service(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=serviceClass(self.new_win)    
        
    def viewservice(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=viewserviceClass(self.new_win)    
        

    
    def logout(self):
        self.root.destroy()
        os.system("python login.py")        
 
if __name__ == "__main__":
    root = tk.ThemedTk()
    root.get_themes()
    root.set_theme("yaru")
    obj = technician(root)
    root.mainloop()


