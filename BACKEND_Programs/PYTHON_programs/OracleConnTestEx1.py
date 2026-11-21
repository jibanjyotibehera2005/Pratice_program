#program for Obtaining the Connection from Oracle DB
#OracleConnTestEx1.py
import oracledb as orc  #Step-1
try:
    connobj=orc.connect("system/tiger@localhost/orcl") #Step-2
    print("Python Program Got Connection from Oracle DB")
    print("Type of connobj=",type(connobj)) # <class, oracledb.Connection>
except orc.DatabaseError as db:
    print("Problem in Oracle DB:",db)
