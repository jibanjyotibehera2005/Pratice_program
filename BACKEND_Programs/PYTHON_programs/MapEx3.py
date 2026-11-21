#program for accepting List of Salaries of Employee
#and Give 50% Hike to Every Employee
#MapEx3.py
print("Enter List of Salaries of Employee Separated by Comma")
Oldsalist=[ float(val) for val in input().split(",") if float(val)>0 ]  # List Comprehension
NewSal=list(map(lambda sal:sal*1.5 , Oldsalist))
print("----------------------------------------------")
print("\tOld Salary\t\tNew Salary")
print("----------------------------------------------")
for old,new in zip(Oldsalist,NewSal):
    print("\t{}\t\t\t\t{}".format(old,new))
print("----------------------------------------------")
