#program for Reading the Records from Table--fetchmany()
#OracleSelectRecordsEx2.py
import oracledb as orc
def selectrecords():
    try:
        con=orc.connect("system/tiger@localhost/orcl")
        cur=con.cursor()
        sq="select * from employee"
        cur.execute(sq)
        print("------------------------------------------")
        records=cur.fetchmany(3)
        for record in records:
            for val in record:
                print("\t{}".format(val),end="\t")
            print()
        print("------------------------------------------")
    except orc.DatabaseError as e:
        print("Problem in Oracle DB:",e)

#Main Program
selectrecords()