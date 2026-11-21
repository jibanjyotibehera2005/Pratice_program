#program for Reading the Records from Table--fetchone()
#OracleSelectRecordsEx1.py
import oracledb as orc
def selectrecords():
    try:
        con=orc.connect("system/tiger@localhost/orcl")
        cur=con.cursor()
        sq="select * from employee"
        cur.execute(sq)
        while(True):
            record = cur.fetchone()
            if(record!=None):
                for val in record:
                    print("\t{}".format(val),end="\t")
                print()
            else:
                break
    except orc.DatabaseError as e:
        print("Problem in Oracle DB:",e)

#Main Program
selectrecords()