#program for Updating sal and comp name Based on Empno
#MySQLUpdateRecordsEx.py
import mysql.connector as orc
def recordupdate():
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
            empno=int(input("Enter employee number for updating sal and comp name:"))
            empsal=float(input("Enter employee new salary:"))
            empcompname=input("Enter employee new company name:")
            print("---------------------------------------------")
            uq="update employee set sal=%f ,cname='%s' where eno=%d"
            curobj.execute(uq % (empsal,empcompname,empno) )
            con.commit()
            if (curobj.rowcount > 0):
                print("Record Updated in Table Successfully--verify")
            else:
                print("Record Not Updated")
            print("---------------------------------------------")
            ch = input("Do you want to Update Another Record(yes/no):")
            if (ch.lower() == "no"):
                print("Thx for Using this Program")
                break
        except orc.DatabaseError as err:
            print("Problem in MySQL DB:",err)
#Main Program
recordupdate()