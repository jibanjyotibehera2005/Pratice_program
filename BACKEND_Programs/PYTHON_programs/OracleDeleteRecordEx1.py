#program for deleting the Record Based on Empno
#OracleDeleteRecordEx1.py
import oracledb as orc
def recorddelete():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        dq="delete from employee where eno=125"
        curobj.execute(dq)
        con.commit()
        if(curobj.rowcount>0):
            print("Record Delete in Table Successfully--verify")
        else:
            print("Record Not deleted")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)
#Main Program
recorddelete()
