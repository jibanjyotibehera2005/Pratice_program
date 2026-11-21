#Program for Reading student details by using Classes and Objects
#InstanceMethodEx6.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs = "PYTHON"  # OR Student.crs="PYTHON"
        cls.getcity()  # OR Student.getcity() # Calling Class Level Method from another class level method of same class
    @classmethod
    def getcity(cls):
        cls.city = "HYD"  # OR Student.city="HYD"
        s1=Student() # Object Creation
        s1.readstuddata("First")  # Calling Instance Method from Class Level Method
        s2=Student()  # Object Creation
        s2.readstuddata("Second")  # Calling Instance Method from Class Level Method
        s1.dispstuddata("First") # Calling Instance Method from Class Level Method
        s2.dispstuddata("Second") # Calling Instance Method from Class Level Method
    def readstuddata(self,objinfo):
        print("Enter {} Student Information".format(objinfo))
        self.sno=int(input("\tEnter Student Number:"))
        self.name=input("\tEnter Student Name:")
        self.marks=float(input("\tEnter Student Marks:"))
    def dispstuddata(self,objinfo):
        print("{} Student Information".format(objinfo))
        print("\tStudent Number:{}".format(self.sno))
        print("\tStudent Name:{}".format(self.name))
        print("\tStudent Marks:{}".format(self.marks))
        print("\tSTUDENT COURSE:{}".format(Student.crs))
        print("\tSTUDENT CITY:{}".format(Student.city))
#Main Program
#Create Two Student Objects
Student.getcrs() # Calling Class Level Method