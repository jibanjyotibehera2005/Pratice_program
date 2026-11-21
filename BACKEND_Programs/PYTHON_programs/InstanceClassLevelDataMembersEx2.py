#Program for Storing sno,sname ,marks and Course and City for all Student  By using Classes and Objects
#InstanceClassLevelDataMembersEx1.py
class Student:
    crs="PYTHON"
    city="HYD"  # Here crs and city are Called Class Level Data Members

#Main Program
#Create Two Objects of Student Class
s1=Student()
s2=Student()
print("---------------------------------------------")
#Add sno,name and marks(Instance Data Members) to s1---Through an Object
s1.sno=int(input("Enter First Student Number:"))
s1.name=input("Enter First Student Name:")
s1.marks=float(input("Enter First Student Marks:"))
print("---------------------------------------------")
#Add sno,name and marks(Instance Data Members) to s2---Through an Object
s2.sno=int(input("Enter Second Student Number:"))
s2.name=input("Enter Second Student Name:")
s2.marks=float(input("Enter Second Student Marks:"))
#Display the Instance Data Members of s1 Object
print("-----------------------------------------")
print("First Object s1 Data")
print("-----------------------------------------")
print("\tStudent Number:{}".format(s1.sno))
print("\tStudent Name:{}".format(s1.name))
print("\tStudent Marks:{}".format(s1.marks))
print("\tSTUDENT COURSE=",Student.crs)
print("\tSTUDENT CITY=",Student.city)
print("-----------------------------------------")
print("Second Object s2 Data")
print("-----------------------------------------")
print("\tStudent Number:{}".format(s2.sno))
print("\tStudent Name:{}".format(s2.name))
print("\tStudent Marks:{}".format(s2.marks))
print("\tSTUDENT COURSE=",Student.crs)
print("\tSTUDENT CITY=",Student.city)
print("-----------------------------------------")

