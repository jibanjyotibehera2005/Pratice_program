#Program for Storing sno,sname and marks By using Classes and Objects
#InstanceDataMembersEx2.py
class Student:pass

#Main Program
#Create Two Objects of Student Class
s1=Student()
s2=Student()
print("Content s1 before adding the Data={} No. of Values={}".format(s1.__dict__,len(s1.__dict__)))
print("Content s2 before adding the Data={} No. of Values={}".format(s2.__dict__,len(s2.__dict__)))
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
print("Content s1 before adding the Data={} No. of Values={}".format(s1.__dict__,len(s1.__dict__)))
print("-----------------------------------------")
print("Second Object s2 Data")
print("-----------------------------------------")
print("Content s2 before adding the Data={} No. of Values={}".format(s2.__dict__,len(s2.__dict__)))
print("-----------------------------------------")
