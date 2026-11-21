#program for Generating all Even Numbers with in N where N is +VE--Logic-1
#WhileLoopEx3.py
n=int(input("Enter How Many Even values u want to Generate:")) #n=10
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("----------------------------------------------")
    print("Even Numbers within:{}".format(n))
    print("----------------------------------------------")
    i=1
    while(i<=n):
        if(i%2==0):
            print("\t{}".format(i))
        i=i+1
    else:
        print("----------------------------------------------")
