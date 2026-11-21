#program for Generating Mul Table for N where N is +VE
#MulTableEx1.py
n=int(input("Enter a Numerical Interger for Generating Mul Table:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------------")
    print("Mul table for:{}".format(n))
    print("---------------------------------------------")
    i=1
    while(i<=10):
        print("\t{} x {}={}".format(n,i,n*i))
        i=i+1
    else:
        print("---------------------------------------------")