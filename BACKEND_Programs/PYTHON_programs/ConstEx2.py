#ConstEx1.py
class Employee:
    def __init__(self,eno,name): # Parameterized Constructor
        print("I am from Parameterized Constructor")
        self.eno=eno
        self.name=name
        print("\tEmp Number:{}".format(self.eno))
        print("\tEmp Name:{}".format(self.name))
        print("---------------------------------------")
#Main Program
e1=Employee(100,"RS") # Object Creation--Makes the PVM to Call Parameterized Constructor
e2=Employee(200,"TR") # Object Creation--Makes the PVM to Call Parameterized Constructor
e3=Employee(300,"DR") # Object Creation--Makes the PVM to Call Parameterized  Constructor
