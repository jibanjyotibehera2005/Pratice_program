#Program for Getting Col Names (Meta Data)
#OracleMetaDataEx.py
import oracledb as orc
def selectcolnames():
    try:
        con=orc.connect("system/tiger@localhost/orcl")
        cur=con.cursor()
        sq="select * from employee"
        cur.execute(sq)
        print("------------------------------------------")
        records=cur.fetchall()
        #Here 'description' is one of the Pre-Defined attrobuite Present in cursor object
        #Used for Obtaining Meta Data (Column Information)
        for colinfo in cur.description:
            print("\t{}".format(colinfo[0]),end="\t")
        print()
        print("------------------------------------------")
    except orc.DatabaseError as e:
        print("Problem in Oracle DB:",e)

#Main Program
selectcolnames()