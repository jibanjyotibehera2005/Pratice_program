#program for Finding Sum of N Natual Numbers
#NatNumEx1.py
n=int(input("Enter How Many Natual Numbers Sum u want:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------------")
    print("List of Natual Nums")
    print("---------------------------------------------")
    s=0  # here s is Called Additive Identity--used for accumulating sum of all Elements
    i=1 # Initilization part for Natural Number Generation
    while(i<=n):
        print("\t{}".format(i))
        s=s+i # Accumulating sum of Consecutive Natural Numbers
        i = i + 1
    else:
        print("---------------------------------------------")
        print("Sum={}".format(s))
        print("---------------------------------------------")