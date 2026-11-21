#Program for Generating N to 1 Value where N Must Be +VE
#WhileLoopEx2.py
n=int(input("Enter How Many values u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------")
    print("Numbers from {} to 1".format(n))
    print("---------------------------------------")
    while(n>=1):
        print("\t{}".format(n))
        n=n-1
    else:
        print("---------------------------------------")
    print("Program Execution Completed")