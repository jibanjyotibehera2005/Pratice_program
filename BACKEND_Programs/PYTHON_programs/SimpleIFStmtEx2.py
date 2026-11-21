#program for accepting a Numerical value and decide
#Whether It is +VE or -VE or ZERO
#SimpleIFStmtEx2.py
value=float(input("Enter Any Numerical Value:"))
if(value>0):
    print("\t{} is +VE".format(value))
if(value<0):
    print("\t{} is -VE".format(value))
if(value==0):
    print("\t{} is Zero".format(value))
print("Program Execution Completed")