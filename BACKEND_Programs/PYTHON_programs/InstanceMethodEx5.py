#Program for Reading student details by using Classes and Objects
#InstanceMethodEx5.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs = "PYTHON"  # OR Student.crs="PYTHON"
        cls.getcity()  # OR Student.getcity() # Calling Class Level Method from another class level method of same class
    @classmethod
    def getcity(cls):
        cls.city = "HYD"  # OR Student.city="HYD"
    def readstuddata(self,objinfo):
        print("Enter {} Student Information".format(objinfo))
        self.sno=int(input("\tEnter Student Number:"))
        self.name=input("\tEnter Student Name:")
        self.marks=float(input("\tEnter Student Marks:"))
    def dispstuddata(self,objinfo):
        Student.getcrs()#Calling Class Level Method from Instance Method
        print("{} Student Information".format(objinfo))
        print("\tStudent Number:{}".format(self.sno))
        print("\tStudent Name:{}".format(self.name))
        print("\tStudent Marks:{}".format(self.marks))
        print("\tSTUDENT COURSE:{}".format(Student.crs))
        print("\tSTUDENT CITY:{}".format(Student.city))
#Main Program
#Create Two Student Objects
s1=Student()
s2=Student()
#accessing / Calling  Instance Method
s1.readstuddata("First")
print("--------------------------------------------")
s2.readstuddata("Second")
print("--------------------------------------------")
s1.dispstuddata("First")
print("--------------------------------------------")
s2.dispstuddata("Second")
print("--------------------------------------------")
