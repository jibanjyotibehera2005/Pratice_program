#Program for accepting any +VE Numertical and Decide
#Whether It is EVEN OR ODD
#SimpleIFStmtEx3.py
val=float(input("Enter Any Numerical Value:"))
if(val>0) and(val%2==0):
    print("\t{} is EVEN".format(val))
if(val>0) and(val%2!=0):
    print("\t{} is Odd".format(val))
if(val<=0):
    print("\t{} is Negative/zero and Invalid Input".format(val))
