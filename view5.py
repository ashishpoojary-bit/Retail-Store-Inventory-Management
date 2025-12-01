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
        img = img.resize((1400, 1000), Image.ANTIALIAS)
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

        self.product_table=ttk.Treeview(p_frame,columns=("pid","category","name","price","qty","desc"),yscrollcommand=scrolly.set,xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.product_table.xview)
        scrolly.config(command=self.product_table.yview)


        self.product_table.heading("pid",text="P ID")
        self.product_table.heading("category",text="CATEGORY")

        self.product_table.heading("name",text="NAME")
        
        self.product_table.heading("price",text="PRICE")
        self.product_table.heading("qty",text="QUANTITY")
        
        
        self.product_table.heading("desc",text="Description")
        self.product_table["show"]="headings"

        self.product_table.column("pid",width=90)
        self.product_table.column("category",width=100)
        
        self.product_table.column("name",width=100)
        
        self.product_table.column("price",width=100)
        self.product_table.column("qty",width=100)
        
        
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
        self.var_cat.set(row[3]),
        self.var_sup.set(row[1]),
        self.var_name.set(row[9]),
        self.var_wholesale.set(row[4]),
        self.var_price.set(row[5]),
        self.var_qty.set(row[6]),
        self.var_stockin.set(row[7]),
        self.var_status.set(row[8]),
        self.var_desc.set(row[9]),
        

                
    
if __name__=="__main__":
    root=Tk()
    obj=view4Class(root)
    root.mainloop()
