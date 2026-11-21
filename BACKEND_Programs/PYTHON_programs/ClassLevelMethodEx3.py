#ClassLevelMethodEx3.py
class Student:
    @classmethod
    def gercrs(cls):
        cls.crs="PYTHON"  # OR Student.crs="PYTHON"
        cls.getcity() # OR Student.getcity() # Calling Class Level Method from another class level method of same class
    @classmethod
    def getcity(cls):
        cls.city="HYD"    # OR Student.city="HYD"

#Main Program
Student.gercrs() # Calling Class Level Method w.r.t Class Name
print(Student.crs)
print(Student.city)