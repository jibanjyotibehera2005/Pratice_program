#Program for Storing sno,sname and marks By using Classes and Objects
#InstanceDataMembersEx1.py
class Student:pass

#Main Program
#Create Two Objects of Student Class
s1=Student()
s2=Student()
print("ID of s1 Object=",id(s1))
print("ID of s2 Object=",id(s2))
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
print("\tID of s1 Object=",id(s1))
print("-----------------------------------------")
print("Second Object s2 Data")
print("-----------------------------------------")
print("\tStudent Number:{}".format(s2.sno))
print("\tStudent Name:{}".format(s2.name))
print("\tStudent Marks:{}".format(s2.marks))
print("\tID of s2 Object=",id(s2))
print("-----------------------------------------")
