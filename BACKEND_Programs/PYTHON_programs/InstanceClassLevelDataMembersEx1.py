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
s1.sno=10
s1.name="Rossum"
s1.marks=45.67
#Add sno,name and marks(Instance Data Members) to s2---Through an Object
s2.sno=20
s2.name="Travis"
s2.marks=56.78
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

