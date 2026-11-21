#Program for Accepting any Integer Value and Decide
#Whether It is Prime or Not
#BreakStmtEx5.py
n=int(input("Enter Any Integer Value:")) # n=5
if(n<=1):
    print("\t{} is Invalid Input".format(n))
else:
    res="PRIME"
    for i in range(2,n):
        if(n%i==0):
            res="NOT PRIME"
            break
    print("{} is {}".format(n,res))

