#program for Creating an Object of Curesor
#OracleCursorObjEx.py
import oracledb as orc #Step-1
try:
    conobj=orc.connect("system/tiger@localhost/orcl") #Step-2
    print("-------------------------------------------------------------")
    print("Python Program Got Connection from Oracle DB")
    print("Type of conobj=",type(conobj)) # <class, oracledb.Connection>
    print("-------------------------------------------------------------")
    curobj=conobj.cursor()
    print("Python Program Created Cursor object")
    print("Type of curobj=",type(curobj)) # <class, oracledb.Cursor>
except orc.DatabaseError as err:
    print("Problem in Oracle DB:", err)

