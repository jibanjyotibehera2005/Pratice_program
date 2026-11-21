#program for Creating Table employee in batch4pm batabase
#MYSQLTableCreateEx.py
import mysql.connector as mc #Step-1
def createtable():
    try:
        con=mc.connect(host="127.0.0.1",
                       user="root",
                       passwd="root",
                       use_pure=True,
                       database="batch4pm") #Step-2
        cur=con.cursor() #Step-3
        #Step-4
        tq="create table student(sno int primary key,name varchar(10) not null,marks float not null,cname varchar(10) not null)"
        cur.execute(tq)
        print("Table Created successfully") #Step-5
    except mc.DatabaseError as db:
        print("Problem in MYSQL:",db)
#Main Program
createtable()