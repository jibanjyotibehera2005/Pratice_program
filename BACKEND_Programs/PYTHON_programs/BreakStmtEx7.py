#Program for Accepting any Integer Value and Decide
#Whether It is Prime or Not
#BreakStmtEx7.py
n=int(input("Enter Any Integer Value:")) # n=5
if(n<=1):
    print("\t{} is Invalid Input".format(n))
else:
    res=False
    for i in range(2,n):
        if(n%i==0):
            res=True
            break
    print("\t{} is {}".format(n,"NOT PRIME" if res else "PRIME"))
