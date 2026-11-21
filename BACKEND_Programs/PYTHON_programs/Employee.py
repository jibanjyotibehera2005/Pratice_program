#Employee.py<------Module Name
class Employee:
    def __init__(self,eno,name,salary):
        self.eno=eno
        self.name=name
        self.salary=salary
    def dispempdata(self):
        print("\t{}\t{}\t{}".format(self.eno,self.name,self.salary))