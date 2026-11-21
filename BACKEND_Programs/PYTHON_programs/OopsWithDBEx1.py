#Program for Reading Student Data and Save It as Record
# in Student Table in MySQL
#OopsWithDBEx1.py
import mysql.connector as mc
class Student:
    def readstuddata(self):
        while(True):
            try:
                self.sno = int(input("\tEnter Student Number:"))
                self.name = input("\tEnter Student Name:")
                self.marks = float(input("\tEnter Student Marks:"))
                self.cname = input("\tEnter Student College Name:")
            except ValueError:
                print("\tEnter a Valid Student Number/marks--try again")
            else:
                break
    def savestuddata(self):
        try:
            con=mc.connect(host="localhost",
                           user="root",
                           passwd="root",
                           database="batch4pm",
                           use_pure=True)
            cur=con.cursor()
            iq="insert into student values(%d,'%s',%f,'%s')" % (self.sno,self.name,self.marks,self.cname)
            cur.execute(iq)
            con.commit()
            print("{} Record Inserted Sucessfully".format(cur.rowcount))
        except mc.DatabaseError as e:
            print("Problem in MySQL:",e)
#Main Program
s=Student()
s.readstuddata()
s.savestuddata()
