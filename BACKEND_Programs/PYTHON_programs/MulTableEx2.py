#program for Generating Mul Table for N where N is +VE
#MulTableEx2.py
n=int(input("Enter a Numerical Interger for Generating Mul Table:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------------")
    print("Mul table for:{}".format(n))
    print("---------------------------------------------")
    for i in range(1,11):
        print("\t{} x {}={}".format(n, i, n * i))
    else:
        print("---------------------------------------------")