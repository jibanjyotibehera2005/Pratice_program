#Program for Creating a Table Employee in Oracle Database
#OracleTableCreateEx.py
import oracledb as orc #Step-1
def createTable():
    try:
        con=orc.connect("system/tiger@localhost/orcl") #Step-2
        curobj=con.cursor() #Step-3
        #Step-4
        tc="create table teacher(tno number(2) primary key, name varchar2(10) not null, sub varchar2(10) not null)"
        curobj.execute(tc)
        print("Table Created Successfully--verify")
    except orc.DatabaseError as err:
        print("Problem in Oracle DB:",err)

#Main Program
createTable()