#program for accepting List of Salaries of Employee
#and Give 50% Hike to Every Employee
#MapEx1.py
def hike(sal):
    return sal+sal*50/100

#Main Program
print("Enter List of Salaries of Employee Separated by Comma")
Oldsalist=[ float(val) for val in input().split(",") if float(val)>0 ]  # List Comprehension
mapobj=map(hike,Oldsalist) # Here mapobj is an object of <class, map>
#Type Cast map object into list/tuple/set
NewSal=list(mapobj)
print("----------------------------------------------")
print("\tOld Salary\t\tNew Salary")
print("----------------------------------------------")
for old,new in zip(Oldsalist,NewSal):
    print("\t{}\t\t\t\t{}".format(old,new))
print("----------------------------------------------")
