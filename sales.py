from tkinter import*
from PIL import Image,ImageTk    #pip install pillow for jpg or gif
from tkinter import ttk,messagebox
import sqlite3
import os
from tkcalendar import DateEntry
from graphdata import graphdataClass
class salesClass:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1100x500+160+130")
        self.root.title("Sri Computer Sales")
        self.root.config(bg="white")
        self.root.focus_force()


          # open and resize the image
        img = Image.open("images/d81.jpg")
        img = img.resize((1400, 1000), Image.ANTIALIAS)
        self.bg = ImageTk.PhotoImage(img)

        # set the image as the background
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)


        self.bill_list=[]
        self.var_invoice=StringVar()

        #======title===
        lbl_title=Label(self.root,text="View Customer Bills",font=("Times new roman",35),bg="#907104",fg="white").pack(side=TOP,fill=X,padx=3,pady=10)

        lbl_invoice=Label(self.root,text="Invoice No.",font=("times new roman",15),bg="white").place(x=50,y=100)

        lbl_invoice=Entry(self.root,textvariable=self.var_invoice,font=("times new roman",15),bg="lightyellow").place(x=160,y=100,width=180,height=28)

        btn_search=Button(self.root,text="Search",command=self.search,font=("times new roman",15,"bold"),bg="#2196f3",fg="white",cursor="hand2").place(x=360,y=100,width=120,height=28)
        btn_clear=Button(self.root,text="Clear",command=self.clear,font=("times new roman",15,"bold"),bg="lightgray",cursor="hand2").place(x=490,y=100,width=120,height=28)

        btn_delete = Button(self.root, text="Delete", command=self.delete_bill, font=("times new roman", 15, "bold"), bg="red", fg="white", cursor="hand2")
        btn_delete.place(x=410, y=550, width=120, height=28)


        btn_delete_all = Button(self.root, text="Delete All", command=self.delete_all, font=("times new roman", 15, "bold"), bg="red", fg="white", cursor="hand2")
        btn_delete_all.place(x=570, y=550, width=120, height=28)


        #======bill list====
        sales_Frame=Frame(self.root,bd=3,relief=RIDGE)
        sales_Frame.place(x=50,y=140,width=200,height=380)


        scrolly=Scrollbar(sales_Frame,orient=VERTICAL)
        self.Sales_List=Listbox(sales_Frame,font=("goudy old style",15),bg="white",yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Sales_List.yview)
        self.Sales_List.pack(fill=BOTH,expand=1)
        self.Sales_List.bind("<ButtonRelease-1>",self.get_data)

        #===bill area=====
        bill_Frame=Frame(self.root,bd=3,relief=RIDGE)
        bill_Frame.place(x=280,y=140,width=410,height=380)


        lbl_title2=Label(bill_Frame,text="Customer Bill Area",font=("Times new roman",25),bg="darkred",fg="white").pack(side=TOP,fill=X)


        scrolly2=Scrollbar(bill_Frame,orient=VERTICAL)
        self.bill_area=Text(bill_Frame,bg="lightyellow",yscrollcommand=scrolly.set)
        scrolly.pack(side=RIGHT,fill=Y)
        scrolly.config(command=self.Sales_List.yview)
        self.bill_area.pack(fill=BOTH,expand=1)

        #=====image======
        '''
        self.bill_photo=Image.open("images/cat2.jpg")
        self.bill_photo=self.bill_photo.resize((450,300),Image.ANTIALIAS)
        self.bill_photo=ImageTk.PhotoImage(self.bill_photo)

        lbl_image=Label(self.root,image=self.bill_photo,bd=0)
        lbl_image.place(x=750,y=110)
        '''
        self.show()
       #========================================
    def show(self):
        del self.bill_list[:]
        self.Sales_List.delete(1,END)
       # print(os.listdir('../IMS'))
        for i in os.listdir('bill'):
                #print(i.split('.'),i.split('.')[-1])
                if i.split('.')[-1]=='txt':
                     self.Sales_List.insert(END,i)
                     self.bill_list.append(i.split('.')[0])

    def get_data(self, ev):
        index_ = self.Sales_List.curselection()
        file_name = self.Sales_List.get(index_)
        self.var_invoice.set(file_name.split('.')[0])  # Set invoice number in the variable
        self.bill_area.delete('1.0', END)
        fp = open(f'bill/{file_name}', 'r')
        for i in fp:
            self.bill_area.insert(END, i)
        fp.close()

    def search(self):
         if self.var_invoice.get()=="":
              messagebox.showerror("Error","Invoice no.should be required",parent=self.root)
         else:
              if self.var_invoice.get() in self.bill_list:
                fp=open(f'bill/{self.var_invoice.get()}.txt','r')
                self.bill_area.delete('1.0',END) 
                for i in fp:
                    self.bill_area.insert(END,i)
                fp.close()
              else: 
                 messagebox.showerror("Error","Invalid Invoice No.",parent=self.root)


    def delete_bill(self):
        if self.var_invoice.get() == "":
            messagebox.showerror("Error", "Invoice no. should be required", parent=self.root)
        else:
            if self.var_invoice.get() in self.bill_list:
                # Delete the file
                file_name = f'bill/{self.var_invoice.get()}.txt'
                os.remove(file_name)
                messagebox.showinfo("Success", "Bill deleted successfully", parent=self.root)
                self.clear()
            else:
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)


    def delete_all(self):
        response = messagebox.askyesno("Confirm", "Are you sure you want to delete all bills?", parent=self.root)
        if response == 1:
            for bill in self.bill_list:
                file_name = f'bill/{bill}.txt'
                os.remove(file_name)
            messagebox.showinfo("Success", "All bills deleted successfully", parent=self.root)
            self.clear()
                
                
              
    def clear(self):
        self.var_invoice.set("")
        self.show()
        self.bill_area.delete('1.0', END)
    
               

if __name__=="__main__":
    root=Tk()
    obj=salesClass(root)
    root.mainloop()

