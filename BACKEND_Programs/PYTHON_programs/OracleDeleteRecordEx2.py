#program for deleting the Record Based on Empno
#OracleDeleteRecordEx2.py
import oracledb as orc
def recorddelete():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        #Accept the employee number to delete record
        print("---------------------------------------------")
        empno=int(input("Enter employee number for deleting the Record"))
        print("---------------------------------------------")
        dq="delete from employee where eno=%d" %empno
        curobj.execute(dq)
        con.commit()
        if (curobj.rowcount > 0):
            print("Record Delete from Table Successfully--verify")
        else:
            print("Record Not Deleted")
        print("---------------------------------------------")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)
#Main Program
recorddelete()