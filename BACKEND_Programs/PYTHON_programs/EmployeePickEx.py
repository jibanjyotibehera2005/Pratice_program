#EmployeePickEx.py
from Employee import Employee
import pickle
class EmployeePick:
    def saveempdata(self):
        with open("emp.pick","ab") as fp:
            #acccept the employee data from Key Board
            print("-"*50)
            empno = int(input("Enter Employee Number:"))
            empname = input("Enter Employee Name:")
            empsal = float(input("Enter Employee Salary:"))
            print("-" * 50)
            eo=Employee(empno,empname,empsal) # Object Creation
            #Save eo object data into the file
            pickle.dump(eo,fp)
            print("Employee Object Data Saved in file")
            print("-" * 50)

#Main Program
EmployeePick().saveempdata() # Calling Instance Method w.r.t Name-Less Object