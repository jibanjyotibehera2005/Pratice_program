#KVRMaths.py<--File Name<---Module Name
def factorial(n):
    if(n<0):
        print("\t{} is Invalid Input".format(n))
    else:
        fact=1
        for i in range(1,n+1):
            fact=fact*i
        else:
            print("Factorial({})={}".format(n,fact))
