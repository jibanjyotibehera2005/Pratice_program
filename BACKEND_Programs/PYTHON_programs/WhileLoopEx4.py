#program for Generating all Even Numbers with in N where N is +VE--Logic-2
#WhileLoopEx4.py
n=int(input("Enter How Many Even values u want to Generate:")) #n=10
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("----------------------------------------------")
    print("Even Numbers within:{}".format(n))
    print("----------------------------------------------")
    i=2
    while(i<=n):
        print("\t{}".format(i))
        i=i+2
    else:
        print("----------------------------------------------")
