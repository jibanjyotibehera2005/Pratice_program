#Non-ConstEx.py
class Employee:
    def getempvals(self):
        self.eno=10
        self.ename="RS"

#Main Program
e=Employee() # Object Creation
print(e.__dict__)
e.getempvals() # Explicitly Calling Instance Method to place the Data in Object
print(e.__dict__)
