from tkinter import*
from PIL import ImageTk
from tkinter import messagebox
import sqlite3
import os
import email_pass
import smtplib
import time
class Login_System:
    def __init__(self,root):
        self.root=root
        self.root.title("Sri Computer Sales")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="WHITE")
         

        self.otp=''
        #======adding login image======
        self.phone_image=ImageTk.PhotoImage(file="images/dd36.jpg")
        self.lbl_Phone_image=Label(self.root,image=self.phone_image,bd=0).place(x=10,y=0)


        #======login frame===
        self.employee_id=StringVar()
        self.password=StringVar()

        login_frame=Frame(self.root,bd=2,relief=RIDGE,bg="yellow")
        login_frame.place(x=620,y=90,width=350,height=460)

        

        title=Label(login_frame,text="Sri\nComputer Sales\n ",font=("Elephant",25,"bold"),bg="YELLOW",fg="BLUE").place(x=0,y=15,relwidth=1)
        
        lbl_user=Label(login_frame,text="Employee ID",font=("Andalus",15,"bold"),bg="yellow",fg="black").place(x=50,y=110)
        
        txt_employee_id=Entry(login_frame,textvariable=self.employee_id,font=("times new roman",15),bg="#AD9ECD").place(x=50,y=150,width=250)

        lbl_pass=Label(login_frame,text="Password",font=("Andalus",15,"bold"),bg="yellow",fg="black").place(x=50,y=200)
        txt_pass=Entry(login_frame,textvariable=self.password,show="*",font=("times n ew roman",15),bg="#AD9ECD").place(x=50,y=240,width=250)

        btn_login=Button(login_frame,command=self.login,text="Login",font=("Arial Rounded MT Bold",15),bg="#00B0F0",cursor="hand2").place(x=50,y=300,width=250,height=35)
        

        hr=Label(login_frame,bg="#00EAB8").place(x=50,y=370,width=250,height=2)
        or_=Label(login_frame,text="OR",bg="yellow",font=("times new roman",15,"bold")).place(x=153,y=355)

        btn_forget=Button(login_frame,text="Forgot Password?",command=self.forget_window,font=("times new roman",13),bg="yellow",fg="blue",cursor="hand2",activebackground="#CEFF8B",activeforeground="blue",bd=0).place(x=105,y=390)

        #========frame2=======
        rigister_frame=Frame(self.root,bd=2,relief=RIDGE,bg="yellow")
        rigister_frame.place(x=620,y=570,width=350,height=60)
        
        lbl_reg=Label(rigister_frame,text="Login for Only Existing User",font=("times new roman",13),bg="blue",fg="white").place(x=70,y=18)
           

    def login(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.employee_id.get() == "" or self.password.get() == "":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
            elif len(self.password.get()) < 8:
                messagebox.showerror("Error", "Password must be at least 8 characters", parent=self.root)
            else:    
                cur.execute("select utype from employee where eid=? AND pass=?", (self.employee_id.get(), self.password.get()))
                user = cur.fetchone()
            if user == None:
                cur.execute("select utype from admin where aid=? AND password=?", (self.employee_id.get(), self.password.get()))
                user = cur.fetchone()
                if user == None:
                    messagebox.showerror("Error", "Invalid employee_id/PASSWORD", parent=self.root)
                else:
                    if user[0] == "Admin":
                        self.root.destroy()
                        os.system("python dashboard.py")
                    else:
                        self.root.destroy()
                        os.system("python employeedashboard.py")
            else:
                if user[0] == "Technician":
                    self.root.destroy()
                    os.system("python Technician.py")
                else:
                    self.root.destroy()
                    os.system("python employeedashboard.py")

        except Exception as ex:
                 messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)


#=====forget password=====
    def forget_window(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            if self.employee_id.get()=="":
                messagebox.showerror("Error","Employee ID must be required",parent=self.root)
            else:
                cur.execute("select email from employee where eid=?",(self.employee_id.get(),))
                email=cur.fetchone()
                if email==None:
                    messagebox.showerror("Error","Invalid Employee ID,try again",parent=self.root)
                else:
                    #=====forget window===
                    self.var_otp=StringVar()
                    self.var_new_pass=StringVar()
                    self.var_conf_pass=StringVar()
                    #call send_email_function()
                    chk=self.send_email(email[0])
                    if chk!='s':
                        messagebox.showerror("Error","Connection Error,try again",parent=self.root)
                    else:


                        self.forget_win=Toplevel(self.root)
                        self.forget_win.title("RESET PASSWORD")
                        self.forget_win.geometry('400x350+500+100')
                        self.forget_win.focus_force()

                        title=Label(self.forget_win,text='Reset Password',font=('goudy old style',15,'bold'),bg="#3f51b5",fg="white").pack(side=TOP,fill=X)
                        lbl_reset=Label(self.forget_win,text="Enter OTP Sent on Rigistered Email",font=("times new roman",15)).place(x=20,y=60)
                        txt_reset=Entry(self.forget_win,textvariable=self.var_otp,font=('times new roman',15),bg="lightyellow",fg="black").place(x=20,y=100,width=250,height=30)
                        self.btn_reset=Button(self.forget_win,text="SUBMIT",command=self.validate_otp,font=('times new roman',15),bg="lightblue")
                        self.btn_reset.place(x=280,y=100,width=100,height=30)

                        lbl_new_pass=Label(self.forget_win,text="New Password",font=("times new roman",15)).place(x=20,y=160)
                        txt_new_pass=Entry(self.forget_win,textvariable=self.var_new_pass,font=('times new roman',15),bg="lightyellow",fg="black").place(x=20,y=190,width=250,height=30)

                        lbl_c_pass=Label(self.forget_win,text="Confirm Password",font=("times new roman",15)).place(x=20,y=225)
                        txt_c_pass=Entry(self.forget_win,textvariable=self.var_conf_pass,font=('times new roman',15),bg="lightyellow",fg="black").place(x=20,y=255,width=250,height=30)

                        self.btn_update=Button(self.forget_win,text="Update",command=self.update_password,state=DISABLED,font=('times new roman',15),bg="lightblue")
                        self.btn_update.place(x=150,y=300,width=100,height=30)


        except Exception as ex:
            messagebox.showerror("Error",f"Error due to  :  {str(ex)}",parent=self.root) 


    def update_password(self):
        if self.var_new_pass.get()=="" or self.var_conf_pass.get()=="":
            messagebox.showerror("Error","Password is required",parent=self.forget_win)
        elif self.var_new_pass.get()!= self.var_conf_pass.get():
            messagebox.showerror("Error","New Password and confirm password should be same",parent=self.forget_win) 
        else:
            con=sqlite3.connect(database=r'ims.db')
            cur=con.cursor()
            try:
                cur.execute("SELECT pass FROM employee WHERE eid=?",(self.employee_id.get(),))
                old_password=cur.fetchone()[0]

                if self.var_new_pass.get()==old_password:
                    messagebox.showerror("Error","Password already exist",parent=self.forget_win)
                else:
                    cur.execute("UPDATE employee SET pass=? WHERE eid=?",(self.var_conf_pass.get(),self.employee_id.get()))
                    con.commit()
                    messagebox.showinfo("Success","Password updated successfully",parent=self.forget_win)
                    self.forget_win.destroy()
            except Exception as ex:
                messagebox.showerror("Error",f"Error due to  :  {str(ex)}",parent=self.root) 



    def validate_otp(self):
        if int(self.otp)==int(self.var_otp.get()):
            self.btn_update.config(state=NORMAL)
            self.btn_reset.config(state=DISABLED)
        else:
            messagebox.showerror("Error","Invalid OTP,Try again",parent=self.forget_win)    
        
        
    def send_email(self,to_):
        s=smtplib.SMTP('smtp.gmail.com',587)
        s.starttls()
        email_=email_pass.email_
        pass_=email_pass.pass_

        s.login(email_,pass_)

        self.otp=int(time.strftime("%H%S%M"))+int(time.strftime("%S")) 

        subj='IMS-Reset Password OTP'
        msg=f'Dear Sir/Madum,\n\nYour Reset OTP is {str(self.otp)}.\n\nwith Regards,\nIMS Team'
        msg="Subject:{}\n\n{}".format(subj,msg)
        s.sendmail(email_,to_,msg)
        chk=s.ehlo()
        if chk[0]==250:
            return 's'
        else:
            return 'f'
             
                            
root=Tk()
obj=Login_System(root)
root.mainloop()





