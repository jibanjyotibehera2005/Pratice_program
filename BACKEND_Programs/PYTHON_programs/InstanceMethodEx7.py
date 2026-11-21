#Program for Reading student details by using Classes and Objects
#InstanceMethodEx7.py
class Student:
    @classmethod
    def getcrs(cls):
        cls.crs = "PYTHON"  # OR Student.crs="PYTHON"
        cls.getcity()  # OR Student.getcity() # Calling Class Level Method from another class level method of same class
    @classmethod
    def getcity(cls):
        cls.city = "HYD"  # OR Student.city="HYD"
        Student().readstuddata("First")  # Name-Less Object-->Calling Instance Method from Class Level Method
        Student().readstuddata("Second")  # Names-less Object -->Calling Instance Method from Class Level Method
    def readstuddata(self,objinfo):
        print("Enter {} Student Information".format(objinfo))
        self.sno=int(input("\tEnter Student Number:"))
        self.name=input("\tEnter Student Name:")
        self.marks=float(input("\tEnter Student Marks:"))
        self.dispstuddata(objinfo) # Calling Instance method from instance method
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