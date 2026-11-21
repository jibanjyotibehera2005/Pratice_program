#program for Inserting the Record in employee Table
#MySQLInsertRecordsEx.py
import mysql.connector as orc
def recordinsert():
    while(True):
        try:
            con=orc.connect(host="127.0.0.1",
                       user="root",
                       passwd="root",
                       use_pure=True,
                       database="batch4pm") #Step-2
            curobj=con.cursor() #Step-3
            #Step-4
            #Accept the employee Values from Key Board
            print("---------------------------------------------")
            empno=int(input("Enter employee number:"))
            empname=input("Enter employee name:")
            empsal=float(input("Enter employee salary:"))
            empcompname=input("Enter employee company name:")
            print("---------------------------------------------")
            iq="insert into employee values(%d,'%s',%f,'%s')" %(empno,empname,empsal,empcompname)
            curobj.execute(iq)
            con.commit()
            print("{} Record Inserted in Table Successfully--verify".format(curobj.rowcount))
            print("---------------------------------------------")
            ch=input("Do you want to Insert Another Record(yes/no):")
            if(ch.lower()=="no"):
                print("Thx for Using this Program")
                break
        except orc.DatabaseError as err:
            print("Problem in MySQL DB:",err)
#Main Program
recordinsert()