#program for Updating sal and comp name Based on Empno
#OracleUpdateRecordEx1.py
import oracledb as orc
def recordupdate():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        uq="update employee set sal=1.25 where eno=225"
        curobj.execute(uq)
        con.commit()
        if(curobj.rowcount>0):
            print("Record Updated in Table Successfully--verify")
        else:
            print("Record Not Updated")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)
#Main Program
recordupdate()
