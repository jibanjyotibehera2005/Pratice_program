#program for Obtaining the Connection from Oracle DB
#OracleConnTestEx2.py
import oracledb as orc  #Step-1
try:
    connobj=orc.connect("system/tiger@127.0.0.1/orcl")  #Step-2
    print("Python Program Got Connection from Oracle DB")
    print("Type of connobj=",type(connobj)) # <class, oracledb.Connection>
except orc.DatabaseError as db:
    print("Problem in Oracle DB:",db)
