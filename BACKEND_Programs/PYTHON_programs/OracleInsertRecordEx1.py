#program for Inserting the Record in employee Table
#OracleInsertRecordEx1.py
import oracledb as orc
def recordinsert():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        iq="insert into employee values(500,'Dennis',4.5,'Bell')"
        curobj.execute(iq)
        con.commit()
        print("Record Inserted in Table Successfully--verify")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)
#Main Program
recordinsert()