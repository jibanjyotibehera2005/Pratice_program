#program for Reading Employee Values from Key Board
# and Save them in file By using Pickling Concept
#EmpPick.py
import pickle
def saveempdata():
    with open("emp.pick","ab") as fp:
        while(True):
            #accept the Employee from Key Board
            print("------------------------------------")
            empno=int(input("Enter Employee Number:"))
            empname=input("Enter Employee Name:")
            empsal=float(input("Enter Employee Salary:"))
            print("------------------------------------")
            lst=list() #Empty List for adding Employee Values--Iterable Object
            lst.append(empno)
            lst.append(empname)
            lst.append(empsal)
            #save Iterable Object Data in File
            pickle.dump(lst,fp)
            print("\tEmployee data saved in file")
            print("------------------------------------")
            ch=input("Do u want to Insert Another Record(yes/no):")
            if(ch.lower()=="no"):
                print("Thx for Using this Program")
                break

#Main Program
saveempdata()
