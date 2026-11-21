#MySQLConnTestEx2.py
import mysql.connector as mc
try:
    con=mc.connect(host="127.0.0.1",
                   user="root",
                   passwd="root",
                   use_pure=True)
    print("Python Program Got Connection from MySQL")
except mc.DatabaseError as db:
    print("Problem in MYSQL:",db)