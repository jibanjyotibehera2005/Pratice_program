#Program for altering the  Employee Table by adding new Column
#OracleAlterTableEx2.py
import oracledb as orc
def tablealter():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        aq="alter table employee add(cname varchar2(10) not null)"
        curobj.execute(aq)
        print("Table Altered Successfully--verify")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)

#Main Program
tablealter()