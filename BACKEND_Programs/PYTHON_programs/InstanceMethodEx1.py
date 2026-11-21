#Program for Reading student details by using Classes and Objects
#InstanceMethodEx1.py
class Student:
    def readstuddata(self):
        print("\tI am from readstuddata()--Mem Addr of Current object=",id(self))

#Main Program
#Create Two Student Objects
s1=Student()
print("Address of s1 in main program=",id(s1))
s2=Student()
print("Address of s2 in main program=",id(s2))
#accessing / Calling  Instance Method
s1.readstuddata()
s2.readstuddata()
