#Program for accepting any +VE Numerical and Decide
#Whether It is EVEN OR ODD
#IfElseStmtEx3.py
val=float(input("Enter Any Numerical Value:"))
if(val>0) and(val%2==0):
    print("\t{} is EVEN".format(val))
else:
    if(val>0) and(val%2!=0):
        print("\t{} is Odd".format(val))
    else:
        print("\t{} is Negative/zero and Invalid Input".format(val))
