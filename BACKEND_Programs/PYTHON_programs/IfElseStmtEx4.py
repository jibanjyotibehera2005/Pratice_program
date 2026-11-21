#program for Cal si If All Inputs are +VE
#Otherwise Give appropriate Error Message
#IfElseStmtEx4.py
p=float(input("Enter Principle Amount:")) # p=1000
t=float(input("Enter Time:")) #t=3
r=float(input("Enter Rate of Interest:")) #r=2
if (p>0) and (t>0) and (r>0):
    si=(p*t*r)/100
    print("-"*50)
    print("\tPrinciple Amount:{}".format(p))
    print("\tTime:{}".format(t))
    print("\tRate of Interest:{}".format(r))
    print("\tSIMPLE INTEREST={}".format(si))
    print("-" * 50)
else:
    if p<=0:
        print("\t{} is Invalid Principle Amount".format(p))
    if(t <= 0):
        print("\t{} is Invalid Time".format(t))
    if (r <= 0):
        print("\t{} is Invalid Rate of Interest".format(r))
print("Program Execution Completed")