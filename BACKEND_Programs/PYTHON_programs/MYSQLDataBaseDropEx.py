#Program forDroping the Data base from MySQL 'batch9am'
#MYSQLDataBaseDropEx.py
import mysql.connector as mc #Step-1
def createDB():
    try:
        con=mc.connect(host="127.0.0.1",
                       user="root",
                       passwd="root",
                       use_pure=True) #Step-2
        cur=con.cursor() #Step-3
        #Step-4
        cur.execute("drop database batch9am")
        print("Database dropped successfully") #Step-5
    except mc.DatabaseError as db:
        print("Problem in MYSQL:",db)
#Main Program
createDB()