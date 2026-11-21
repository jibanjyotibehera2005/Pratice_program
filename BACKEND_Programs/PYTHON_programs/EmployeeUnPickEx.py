#EmployeeUnPickEx.py
import pickle
class EmployeeUnPick:
    def readrecords(self):
        try:
            with open("emp.pick","rb") as fp:
                print("----------------------------------")
                while(True):
                    try:
                        record = pickle.load(fp)  # Here record is of type <class,Employee.Employee>
                        record.dispempdata()
                    except EOFError:
                        print("----------------------------------")
                        break
        except FileNotFoundError:
            print("File Does not Exist")

#Main Program
EmployeeUnPick().readrecords()