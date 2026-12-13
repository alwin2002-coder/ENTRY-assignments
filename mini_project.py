import sqlite3

con=sqlite3.connect("mini_project.db")
c=con.cursor()
c.execute("PRAGMA foreign_key = ON" )

c.execute("""
    create table if not exists investors(  
    id integer primary key,
    user_name text,
    user_id text unique,
    password text,
    role
    );
""")

c.execute("""
    create table if not exists portfolio(
    id integer primary key,
    etf_name text,
    invested_amount text,
    invested_date integer,
    uid integer,
    FOREIGN KEY (uid) REFERENCES investors(id) ON DELETE CASCADE
    );
""")

def registration():

    user_name=input("enter your name :")
    user_id=input("enter user id :")
    password=input("enter the password :")
    role=input("enter your role (admin/investor) :")

    c.execute("""
    insert into investors(user_name, user_id, password, role)
    values(?,?,?,?);
    
    """,(user_name, user_id, password, role))
    con.commit()

    print("registration is successful")
    login()



def invest_in_etf():
        
    print("welcome invester, please select the options given below")
    print("enter 1 for invest in bitcoin etf")
    print("enter 2 for invest in gold etf")
    print("enter 3 for invest in silver etf")
    print("ener 4 for invest in nifty50 etf")
    choice=input("enter your choice :")

    if choice=="1":
        a=input("enter your id :")
        etf_name="bitcoin etf"
        invested_amount=float(input("enter the amount you want to invest :"))
        invested_date=int(input("enter the date of investment (yyyy/mm/dd) :"))

    elif choice=="2":
        a=input("enter your id :")
        etf_name="gold etf"
        invested_amount=float(input("enter the amount you want to invest :"))
        invested_date=int(input("enter the date of investment (yyyy/mm/dd) :"))

    elif choice=="3":
        a=input("enter your id :")
        etf_name="silver etf"
        invested_amount=float(input("enter the amount you want to invest :"))
        invested_date=int(input("enter the date of investment (yyyy/mm/dd) :"))

    elif choice=="4":
        a=input("enter your id :")
        etf_name="nifty50 etf"
        invested_amount=float(input("enter the amount you want to invest :"))
        invested_date=int(input("enter the date of investment (yyyy/mm/dd) :"))
                    

    else:
        print("invalid choice")

    c.execute("""
        insert into portfolio(etf_name, invested_amount, invested_date, uid)
        values(?,?,?,?);
    """,(etf_name,invested_amount,invested_date,a ))  
    con.commit()
  


def view_portfolio():

    x=input("enter your id :")
    
    c.execute("""
        select id, etf_name, invested_amount, invested_date from portfolio where uid = ?
    """, (x,))
    print(c.fetchall())
 
 

def add_deposit():

    a=input("enter your id :")
    input("enter the etf name :")
    d=float(input("enter the amount you want to deposit :"))
    e=int(input("enter the date of deposit (yyyy/mm/dd) :"))

    c.execute("""
       select * from portfolio
    """) 

    result=c.fetchall()

    if result:
        c.execute("""
            update portfolio set invested_amount = invested_amount + ? , invested_date = ? where uid = ?

        """,(d,e,a))
        con.commit() 

    else:    
        print("invalid user_id or etf_name")  

 
        


def view_investors():

    c.execute("""   
        select user_name from investors
    """)
    for i in c.fetchall():
     print(i)


def view_total_capital():

    c.execute("""
       select sum(invested_amount) from portfolio
    """)
    print(c.fetchall())


def view_all():

    c.execute("""
        select * from portfolio
    """)
    for i in c.fetchall():
        print(i)



def login():
  while True:
    user_id=input("enter your user id :")
    password=input("enter your password :")

    c.execute("""
        select * from investors where user_id=? and password=?

    """,(user_id,password))
    x=c.fetchone()

    if x:
        print("hello", x[1])
        print("login is successful")
        print("-----------------------")
        if x[4]== "investor":
            while True:
                print("enter 1 for invest in etf")
                print("enter 2 for view portfolio")
                print("enter 3 for add deposit")
                choice=int(input("enter your choice :"))

                if choice==1:
                    invest_in_etf()
                elif choice==2:
                    view_portfolio()
                elif choice==3:
                    add_deposit()
                else:
                    print("invalid choice")

                again=input("do again enter yes or no :")
                if again !="yes":
                    break 
        else:
            while True:
                print("enter 1 for view_investors")
                print("enter 2 for view_total_capital")
                print("enter 3 for view_all")
                choice=int(input("enter your choice :"))

                if choice==1:
                    view_investors()
                elif choice==2:
                    view_total_capital()
                elif choice==3:
                    view_all()    
                else:
                    print("invalid choice")        
                
                again=input("do again enter yes or no :")
                if again !="yes":
                    break

    else:
        print("invalid user id or password")




print("welcome to financial portfolio managment")
print("select a choice given below ")
print("enter 1 for registration ")
print("enter 2 for login  ")
choice=input("enter your choice :")

if choice == "1":
    registration()
elif choice == "2":
    login()
else:
    print("invalid choice ")
  