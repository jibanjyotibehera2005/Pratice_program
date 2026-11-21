#Program for Finding Product of 'n' Natural  Numbers
#NatNumsProductEx1.py
n=int(input("Enter How Many Natural Numbers Product You Want :"))# n=5
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    p=1 # Multiplicative Identity
    for val in range(1,n+1):
        print("\t{}".format(val))
        p=p*val
    else:
        print("Product={}".format(p))