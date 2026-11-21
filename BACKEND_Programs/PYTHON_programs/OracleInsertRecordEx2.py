#program for Inserting the Record in employee Table
#OracleInsertRecordEx2.py
import oracledb as orc
def recordinsert():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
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
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)
#Main Program
recordinsert()