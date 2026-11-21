#program for accepting a Numerical value and decide
#Whether It is +VE or -VE or ZERO
#IfElseStmtEx2.py
value=float(input("Enter Any Numerical Value:")) # 0
if(value>0):
    print("\t{} is +VE Value".format(value))
else:
    if(value<0):
        print("\t{} is Negative Value".format(value))
    else:
        print("\t{} is ZERO".format(value))
    print("\tInner if..else stmts")
print("Outer if..else stmt")