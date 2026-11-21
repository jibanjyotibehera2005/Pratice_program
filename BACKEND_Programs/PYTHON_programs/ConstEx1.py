#ConstEx1.py
class Employee:
    def __init__(self): # Default Constructor
        print("I am from Default Constructor")
        self.eno=100
        self.name="RS"
        print("\tEmp Number:{}".format(self.eno))
        print("\tEmp Name:{}".format(self.name))
        print("---------------------------------------")


#Main Program
e1=Employee() # Object Creation--Makes the PVM to Call Default Constructor
e2=Employee() # Object Creation--Makes the PVM to Call Default Constructor
e3=Employee() # Object Creation--Makes the PVM to Call Default Constructor
