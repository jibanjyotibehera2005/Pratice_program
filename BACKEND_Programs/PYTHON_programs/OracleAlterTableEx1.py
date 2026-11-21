#Program for altering the Column Sizes of Employee Table
#OracleAlterTableEx1.py
import oracledb as orc
def tablealter():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        aq="alter table employee modify(eno number(3),name varchar2(15))"
        curobj.execute(aq)
        print("Table Altered Successfully--verify")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)

#Main Program
tablealter()