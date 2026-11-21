#ClassLevelMethodEx2.py
class Student:
    @classmethod
    def gercrs(cls):
        cls.crs="PYTHON"  # OR Student.crs="PYTHON"
    @classmethod
    def getcity(cls):
        cls.city="HYD"    # OR Student.city="HYD"

#Main Program
Student.gercrs() # Calling Class Level Method w.r.t Class Name
Student.getcity() # Calling Class Level Method w.r.t Class Name
print(Student.crs)
print(Student.city)