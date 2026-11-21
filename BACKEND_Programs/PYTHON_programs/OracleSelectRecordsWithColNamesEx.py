#program for Reading Records with Col Names of any Table
#OracleSelectRecordsWithColNamesEx.py
import oracledb as orc
def selectrecords():
    try:
        con=orc.connect("system/tiger@localhost/orcl")
        cur=con.cursor()
        sq="select * from employee"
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
        print("Problem in Oracle DB:",e)

#Main Program
selectrecords()
