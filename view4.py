from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
from tkcalendar import DateEntry
from producrupdate import productupdateClass
class view4Class:
    def __init__(self,root):
        self.root=root
        self.root.geometry("600x600+650+30")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="WHEAT")
        self.root.focus_force()


           # open and resize the image
        img = Image.open("images/d81.jpg")
        #img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        title = Label(self.root, text="Product List", font=("times new roman",25, "bold"), bg="gray", fg="gold").place(x=50, y=100)

  
        #==product frame==
        self.var_searchby=StringVar() 
        self.var_searchtxt=StringVar()

        self.var_pid=StringVar()      
        self.var_cat=StringVar()
        self.var_sup=StringVar()
        self.cat_list=[]
        self.sup_list=[]
        self.var_name=StringVar()
        self.var_wholesale=StringVar()
        self.var_price=StringVar()
        self.var_qty=StringVar()
        self.var_stockin=StringVar()
        self.var_status=StringVar()
        self.var_desc=StringVar()
        
        
         #=======Productdetails===

        p_frame=Frame(self.root,bd=3,relief=RIDGE,bg="skyblue",border=3)
        p_frame.place(x=30,y=160,width=1200,height=250)

        scrolly=Scrollbar(p_frame,orient=VERTICAL)
        scrollx=Scrollbar(p_frame,orient=HORIZONTAL)

        self.product_table=ttk.Treeview(p_frame,columns=("pid","supplier","category","name","wholesale","price","qty","stockin","status","desc"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.product_table.xview)
        scrolly.config(command=self.product_table.yview)


        self.product_table.heading("pid",text="P ID")
        self.product_table.heading("category",text="CATEGORY")
        self.product_table.heading("supplier",text="SUPPLIER")
        self.product_table.heading("name",text="NAME")
        self.product_table.heading("wholesale",text="wholesale")
        self.product_table.heading("price",text="PRICE")
        self.product_table.heading("qty",text="QUANTITY")
        self.product_table.heading("stockin",text="StockIn")
        self.product_table.heading("status",text="STATUS")
        self.product_table.heading("desc",text="Description")
        self.product_table["show"]="headings"

        self.product_table.column("pid",width=90)
        self.product_table.column("category",width=100)
        self.product_table.column("supplier",width=100)
        self.product_table.column("name",width=100)
        self.product_table.column("wholesale",width=100)
        self.product_table.column("price",width=100)
        self.product_table.column("qty",width=100)
        self.product_table.column("stockin",width=100)
        self.product_table.column("status",width=100)
        self.product_table.column("desc",width=100)
        self.product_table.pack(fill=BOTH,expand=1)
        self.product_table.bind("<ButtonRelease-1>",self.get_data)


        self.show()

    #=======================================================
        


    def show(self):
        con=sqlite3.connect(database=r'ims.db')
        cur=con.cursor()
        try:
            cur.execute("select  *  from product")
            rows=cur.fetchall()
            self.product_table.delete(*self.product_table.get_children())
            for row in rows:
                self.product_table.insert('',END,values=row)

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
        self.var_desc.set(row[9]),
        
        edit_button = Button(self.root, text="Edit", command=self.edit_category, font=("gousdy old style", 20), bg="#2196f3", fg="white", cursor="hand2")
        edit_button.place(x=250, y=480, width=100, height=35)

        
        delete_button = Button(self.root, text="Delete", command=self.delete, font=("gousdy old style", 20), bg="red", fg="white", cursor="hand2")
        delete_button.place(x=360, y=480, width=100, height=35)


    def edit_category(self):
        selected_category_id = self.var_pid.get()
        if selected_category_id:
            self.new_win = Toplevel(self.root)
            self.new_obj = productupdateClass(self.new_win, selected_category_id)
        else:
            messagebox.showwarning("Warning", "Please select a product to edit.", parent=self.root)        
    
                                                    

                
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
        self.var_desc.set("")
        self.var_pid.set("")      
        self.var_searchtxt.set("")
        self.var_searchby.set("Select")
        self.show()


if __name__=="__main__":
    root=Tk()
    obj=view4Class(root)
    root.mainloop()

