#ClassLevelMethodEx1.py
class Student:
    @classmethod
    def gercrs(cls):
        cls.crs="PYTHON"  # OR Student.crs="PYTHON"
        cls.city="HYD"    # OR Student.city="HYD"

#Main Program
Student.gercrs() # Calling Class Level Method w.r.t Class Name
print(Student.crs)
print(Student.city)