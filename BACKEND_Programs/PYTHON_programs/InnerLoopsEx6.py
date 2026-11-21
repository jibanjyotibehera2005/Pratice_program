#Program for Generating List of Primes within in the range
#InnerLoopsEx6.py
r=int(input("Enter the Range in which list the Primes:"))
if(r<=1):
    print("\t{} is invalid input".format(r))
else:
    print("List of Primes within :{}".format(r))
    nop=0
    for num in range(2,r+1):#Outer Loop-Supply the Number
        res=True
        for i in range(2,num):#Inner Loop
            if(num%i==0):
                res=False
                break
        if(res):
            nop=nop+1
            print("\t{}".format(num))
    else:
        print("Number of Primes within {}={}".format(r,nop))

