#Program for Generating N to 1 Value where N Must Be +VE
#ForLoopEx2.py
n=int(input("Enter How Many values u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------")
    print("Numbers from {} to 1".format(n))
    print("---------------------------------------")
    for i in range(n,0,-1):
        print("\t{}".format(i))
    else:
        print("---------------------------------------")
    print("Program Execution Completed")