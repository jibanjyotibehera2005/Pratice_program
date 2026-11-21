#Program for Creating the Data base on the Name of 'batch4pm'
#MYSQLDataBaseCreateEx.py
import mysql.connector as mc #Step-1
def createDB():
    try:
        con=mc.connect(host="127.0.0.1",
                       user="root",
                       passwd="root",
                       use_pure=True) #Step-2
        cur=con.cursor() #Step-3
        #Step-4
        dq="create database batch4pm"
        cur.execute(dq) # OR cur.execute("create database batch4pm")
        print("Database created successfully") #Step-5
    except mc.DatabaseError as db:
        print("Problem in MYSQL:",db)
#Main Program
createDB()