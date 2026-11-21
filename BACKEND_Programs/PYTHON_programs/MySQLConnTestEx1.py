#MySQLConnTestEx1.py
import mysql.connector as mc
try:
    con=mc.connect(host="localhost",
                   user="root",
                   password="root",
                   use_pure=True)
    print("Python Program Got Connection from MySQL")
except mc.DatabaseError as db:
    print("Problem in MYSQL:",db)