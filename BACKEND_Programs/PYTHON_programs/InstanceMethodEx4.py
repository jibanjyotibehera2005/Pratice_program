#Program for Reading student details by using Classes and Objects
#InstanceMethodEx4.py
class Student:
    def readstuddata(self,objinfo):
        print("Enter {} Student Information".format(objinfo))
        self.sno=int(input("\tEnter Student Number:"))
        self.name=input("\tEnter Student Name:")
        self.marks=float(input("\tEnter Student Marks:"))
        self.dispstuddata(objinfo) # Calling Instance Method from another Instance Method of same class
    def dispstuddata(self,objinfo):
        print("{} Student Information".format(objinfo))
        print("\tStudent Number:{}".format(self.sno))
        print("\tStudent Name:{}".format(self.name))
        print("\tStudent Marks:{}".format(self.marks))
#Main Program
#Create Two Student Objects
s1=Student()
s2=Student()
#accessing / Calling  Instance Method
s1.readstuddata("First")
print("--------------------------------------------")
s2.readstuddata("Second")
#print("--------------------------------------------")
s2.dispstuddata("Second")
print("--------------------------------------------")