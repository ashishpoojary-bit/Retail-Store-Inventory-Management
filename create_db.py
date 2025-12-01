import sqlite3
def create_db():
    con=sqlite3.connect(database=r'ims.db')
    cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS employee(eid INTEGER PRIMARY KEY AUTOINCREMENT,name text,email text,gender text,contact text,dob text,doj text,pass text,utype text,address text,salary text)")
    con.commit()
    
    cur.execute("CREATE TABLE IF NOT EXISTS supplier(invoice INTEGER PRIMARY KEY AUTOINCREMENT,name text,contact text,email text,address text,desc text)")
    con.commit()
    
    cur.execute("CREATE TABLE IF NOT EXISTS category(cid INTEGER PRIMARY KEY AUTOINCREMENT,name text)")
    con.commit()

    cur.execute("CREATE TABLE IF NOT EXISTS product(pid INTEGER PRIMARY KEY AUTOINCREMENT,supplier text,category text,name text,price text,qty text,stockin text,status text)")
    con.commit()
    
    cur.execute("CREATE TABLE IF NOT EXISTS service(sid INTEGER PRIMARY KEY AUTOINCREMENT,employee text,category text,pname text,mnumber text,desc text,date text,cname text,ccontact text,caddress text,wardate text,warstatus text,replacepart text,endate text,result text,servicecost text)")
    con.commit()
    

create_db()