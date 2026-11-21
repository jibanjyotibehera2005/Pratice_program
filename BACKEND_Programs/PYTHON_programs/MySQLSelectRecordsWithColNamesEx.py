#program for Reading Records with Col Names of any Table
#MySQLSelectRecordsWithColNamesEx.py
import mysql.connector as orc
def selectrecords():
    try:
        con=orc.connect(host="127.0.0.1",
                       user="root",
                       passwd="root",
                       use_pure=True,
                       database="batch4pm") #Step-2
        cur=con.cursor()
        sq="select * from student"
        cur.execute(sq)
        records=cur.fetchall()
        #Code for Getting Column Names
        print("------------------------------------------")
        for colinfo in cur.description:
            print("\t{}".format(colinfo[0]),end="\t")
        print()
        print("------------------------------------------")
        if(len(records)==0):
            print("\tNo records found")
        else:
            #Code for Getting Records
            for record in records:
                for val in record:
                    print("\t{}".format(val),end="\t")
                print()
        print("------------------------------------------")
    except orc.DatabaseError as e:
        print("Problem in MySQL DB:",e)

#Main Program
selectrecords()
