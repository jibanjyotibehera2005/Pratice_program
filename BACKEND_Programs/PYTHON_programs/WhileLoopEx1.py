#Program for Generating 1 to N Value where N Must Be +VE
#WhileLoopEx1.py
n=int(input("Enter How Many values u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------")
    print("Numbers within:{}".format(n))
    print("---------------------------------------")
    i=1  # Initlization Part
    while(i<=n): # Cond Part
        print("\t{}".format(i))
        i=i+1  # Updation Part
    else:
        print("---------------------------------------")
    print("Program Execution Completed")