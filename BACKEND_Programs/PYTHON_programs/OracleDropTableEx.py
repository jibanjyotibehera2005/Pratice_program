#Program for Droping the Table from Oracle DB
#OracleDropTableEx.py
import oracledb as orc
def tabledrop():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        td="drop table student"
        curobj.execute(td)
        print("Table Dropped Successfully--verify")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)

#Main Program
tabledrop()