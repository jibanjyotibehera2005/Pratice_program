#Program for Cal Factorial of a Number=
#FactEx2.py
n=int(input("Enter a Number for Cal Factorial:"))
if(n<0):
    print("\t{} is Invalid Input".format(n))
else:
    fact=1 # Multiplicative Identity
    for i in range(n,0,-1):
        fact=fact*i
    else:
        print("Factorial({})={}".format(n,fact))
