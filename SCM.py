import mysql.connector
con = mysql.connector.connect(host = 'localhost', user = 'root', password = 'creed9781' )

cur = con.cursor()

cur.execute("use scm")

def add():
    a=input("Enter Student ID: ")
    q="select * from stu_det where stu_id='{}'".format(a)
    cur.execute(q)
    r=cur.fetchall()
    if (cur.rowcount==1):
        print("Student ID already Exists!")
    else:
        b=input("Enter student name: ")
        c=int(input("Enter year of study: "))
        q="insert into stu_det values('{}','{}',{})".format(a,b,c)
        cur.execute(q)
        con.commit()
        print("Student Details Added successfully...")


 
def display():
    q="select * from stu_det"
    cur.execute(q)
    r=cur.fetchall()
    print("%10s"%"stu_id","%30s"%"stu_name","%20s"%"year")
    for row in r:

        print("%10s"%row[0],"%30s"%row[1],"%20s"%row[2])


def delete():
    a=input("Enter Student ID: ")
    q="select * from stu_det where stu_id='{}'".format(a)
    cur.execute(q)
    r=cur.fetchall()
    if (cur.rowcount==0):
        print("Sorry! Student ID NOT Found")
    else:
        print("%10s"%"stu_id","%30s"%"stu_name","%20s"%"year")
        for row in r:
            print("%10s"%row[0],"%30s"%row[1],"%20s"%row[2])
        n=input("Do you want to delete this Student data?(Y/N) : ")
        if n.lower()=="y" or n.lower()=="yes":
            query="delete from stu_det where stu_id='{}'".format(a)
            query2="delete from club where stu_id='{}'".format(a)
            cur.execute(query)
            con.commit()
            cur.execute(query2)
            con.commit()
            print("Student Data deleted successfully")

def add_c():
    a=input("Enter Student ID: ")
    n="select * from stu_det where stu_id='{}'".format(a)
    cur.execute(n)
    m=cur.fetchall()
    if (cur.rowcount == 0):
        print("Student ID does not exist!")
    else:
        q="select * from club where stu_id='{}'".format(a)
        cur.execute(q)
        r=cur.fetchall()
        if (cur.rowcount==2):
            print("Student can join maximum of 2 clubs only!")
        else:
            b=input("Enter Club ID: ")
            c=int(input("Club type\n    1.Sports\n  2.Academics\nEnter your choice:  "))

            if (c == 1):
                d = "Sports"
                q="insert into club values('{}','{}','{}')".format(a,b,d)
                cur.execute(q)
                con.commit()
                print("Student Details Added successfully...")
            elif (c == 2):
                d = "Academics"
                q="insert into club values('{}','{}','{}')".format(a,b,d)
                cur.execute(q)
                con.commit()
                print("Student Details Added successfully...")
            else:
                print("Incorrect input")
                add_c()


def display_c():
    q="select * from club"
    cur.execute(q)
    r=cur.fetchall()
    print("%10s"%"stu_id","%10s"%"club_id","%10s"%"club_type")
    for row in r:

        print("%10s"%row[0],"%10s"%row[1],"%10s"%row[2])

def delete_c():
    a=input("Enter Student ID: ")
    q="select * from club where stu_id = '{}'".format(a)
    cur.execute(q)
    r=cur.fetchall()
    if cur.rowcount==0:
        print("Sorry! Student ID NOT Found")
    else:
        
        print("%10s"%"stu_id","%30s"%"Club ID","%20s"%"club type")
        for row in r:
            print("%10s"%row[0],"%30s"%row[1],"%20s"%row[2])
        b = input("Enter Club ID to be deleted: ")
        n=input("Do you want to delete this Student data?(Y/N) : ")
        if n.lower()=="y" or n.lower()=="yes":
            query="delete from club where club_id='{}' AND stu_id='{}'".format(b,a)
            cur.execute(query)
            con.commit()
            print("Student Data deleted successfully")
def update():
    a=input("Enter Student ID: ")
    q="select * from stu_det where stu_id = '{}'".format(a)
    cur.execute(q)
    r=cur.fetchall()
    if cur.rowcount==0:
        print("Sorry! Student ID NOT Found")
    else:
        print("%10s"%"Student ID","%30s"%"Student Name","%10s"%"YEAR")
        for row in r:
            print("%10s"%row[0],"%30s"%row[1],"%10s"%row[2])
        print("1.Update Student name\n")
        print("2.Update Year\n")
        g=input("Enter Your Choice(1/2):")
        print("")
        if (g=="1"):
            n=input("Enter New Student Name:")
            query="update stu_det set stu_name='{}' where stu_id='{}'".format(n,a)
            cur.execute(query)
            con.commit()
        elif (g=="2"):
            p=int(input("Enter New YEAR:"))
            query="update stu_det set year={} where stu_id='{}'".format(p,a)
            cur.execute(query)
            con.commit()
        else:
            print("Incorrect input")
            update()

def update_c():
    a=input("Enter Student ID: ")
    q="select * from club where stu_id = '{}'".format(a)
    cur.execute(q)
    r=cur.fetchall()
    if cur.rowcount==0:
        print("Sorry! Student ID NOT Found")
    else:
        print("%10s"%"Student ID","%10s"%"Club ID","%10s"%"Club Type")
        for row in r:
            print("%10s"%row[0],"%10s"%row[1],"%10s"%row[2])
        x = input("Enter initial Club ID : ")
        y="select * from club where club_id = '{}'".format(x)
        cur.execute(y)
        z=cur.fetchall()
        if cur.rowcount==0:
            print("Sorry! Student ID NOT Found")
        else:
            n=input("Enter New Club ID:")
            query="update club set club_id='{}' where stu_id='{}'".format(n,a)
            cur.execute(query)
            con.commit()
            p=input("Club type\n    1.Sports\n  2.Academics\nEnter your choice(1/2):  ")
            if (p == "1" or p.lower()== "sports"):
                d = "Sports"
                q="update club set club_id='{}',club_type ='{}' where stu_id='{}'".format(n,d,a)
                cur.execute(q)
                con.commit()
                print("Student Details Added successfully...")
            elif (p == "2" or p.lower()== "academics"):
                d = "Academics"
                q="update club set club_id='{}',club_type ='{}' where stu_id='{}'".format(n,d,a)
                cur.execute(q)
                con.commit()
                print("Student Details Added successfully...")
            else:
                print("Incorrect input")
                update_c()



#Main body

print("\n\n")
print("........................STUDENT CLUB MANAGEMENT SYSTEM........................")
print("\n\n")

def scm():
    print("Which section would you like to go to?")
    print("1.Student Section")
    print("2.Club Section")
    print("3.Exit")
    c = int(input("Enter Your choice : "))

    opera(c)
    
    
def opera(c):
    if (c > 3):
        print("Please Enter a VALID input")
        scm()

    elif (c == 1):
            print("Which Operation would you like to perform in students section :")
            print("1.Display Student Data")
            print("2.Add New Student Data")
            print("3.Update Student Data")
            print("4.Delete Student Data")
            print("5.Go to home page.")
            print("6.EXIT program")
            ch = int(input("Enter your choice : "))
            if (ch==1):
                display()
                conti(c)    
            elif (ch==2):
                add()
                conti(c)
            elif (ch==3):
                update()
                conti(c)
            elif (ch==4):
                delete()
                conti(c)
            elif (ch==5):
                scm()
            elif (ch == 6):
                print("..................................Thank you....................................")                
            else :
                print("Please Enter a valid value")
                opera(c)
                

    elif (c == 2):
            print("Which Operation would you like to perform in club section :")
            print("1.Display Student Data")
            print("2.Add New Student Data")
            print("3.Update Student Data")
            print("4.Delete Student Data")
            print("5.Go to home page.")
            print("6.EXIT program")
            ch = int(input("Enter your choice : "))
            if (ch==1):
                display_c()
                conti(c)
            elif (ch==2):
                add_c()
                conti(c)
            elif (ch==3):
                update_c()
                conti(c)
            elif (ch==4):
                delete_c()
                conti(c)
            elif (ch==5):
                scm()
            elif (ch == 6):
                print("..................................Thank you....................................")        
            else :
                print("Please Enter a valid value")
                opera(c)
    else :
        print("Thank you")


def conti(c):
    condi = input("Press Y to continue : ")
    condi = condi.lower() 
    if (condi == "y" or condi == "yes"):
        opera(c)
    else:
        print("..................................Thank you....................................")        
        
                    

scm()















































































































    
    



