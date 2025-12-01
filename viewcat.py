from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
class viewcatClass:
    def __init__(self,root,selected_category_id=""):
        self.root=root
        self.root.geometry("1100x500+160+130")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="White")
        self.root.focus_force()

   # open and resize the image
        img = Image.open("images/d81.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)


        #====variable======
        self.var_cat_id=StringVar()
        self.var_name=StringVar()
        #========title======
        lbl_title=Label(self.root,text="Manage Product Category",font=("Times new roman",30),bg="#907104",fg="white").pack(side=TOP,fill=X,padx=10,pady=2)

        lbl_name=Label(self.root,text="Enter Category Name ",font=("goudy old style",35),bg="wheat",fg="#FF4242").place(x=50,y=160)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("gousdy old style",30),bg="light yellow").place(x=50,y=230,width=300)
        
        Btn_add=Button(self.root,text="Update",command=self.update,font=("gousdy old style",20),bg="#4caf50",fg="white",cursor="hand2").place(x=360,y=240,width=150,height=35)
        Btn_add=Button(self.root,text="Clear",command=self.clear,font=("gousdy old style",20),bg="gray",fg="white",cursor="hand2").place(x=520,y=240,width=150,height=35)
        

        if selected_category_id:
            self.var_cat_id.set(selected_category_id)
            self.get_selected_category()

#========functions======
        

    def get_data(self, ev):
        f = self.category_table.focus()
        content = self.category_table.item(f)
        row = content["values"]
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])


    
    def get_selected_category(self):
        selected_category_id = self.var_cat_id.get()
        if selected_category_id:
            # Get the category details from the database using the selected_category_id
            con = sqlite3.connect(database=r'ims.db')
            cur = con.cursor()
            try:
                cur.execute("SELECT * FROM category WHERE cid=?", (selected_category_id,))
                row = cur.fetchone()
                if row is not None:
                    self.var_name.set(row[1])
            except Exception as ex:
                messagebox.showerror("Error", f"Error due to: {str(ex)}", parent=self.root)

    def edit_category(self):
        selected_category_id = self.var_cat_id.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = viewcatClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a category to edit.", parent=self.root)


    def update(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()

        try:
            if self.var_cat_id.get()=="":
                messagebox.showerror("Error","Category Id Must Be required",parent=self.root)
            else:
                cur.execute("Select *  from category where cid=?",(self.var_cat_id.get(),))
                row=cur.fetchone()
                if row==None:
                    messagebox.showerror("Error","Invalid Category ID",parent=self.root)
                else:
                    cur.execute("Update category set name=? where cid=?",(
                                                    
                                                    self.var_name.get(),
                                                    self.var_cat_id.get(),
                                                    
                                                    
                                        
                    ))
                    con.commit()
                    messagebox.showinfo("Success","Category Updated Successfully",parent=self.root)
                 
                      
        except Exception as ex:
            messagebox.showerror("Error",f"Error due to : {str(ex)}",parent=self.root)


    
    def clear(self):
        self.var_cat_id.set("")
        self.var_name.set("")
        
if __name__=="__main__":
    root=Tk()
    obj=viewcatClass(root)
    root.mainloop()
