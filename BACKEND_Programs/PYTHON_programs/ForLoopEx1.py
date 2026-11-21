#Program for Generating 1 to N Value where N Must Be +VE
#ForLoopEx1.py
n=int(input("Enter How Many values u want to Generate:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    print("---------------------------------------")
    print("Numbers within:{}".format(n))
    print("---------------------------------------")
    for i in range(1,n+1):
        print("\t{}".format(i))
    else:
        print("---------------------------------------")
print("Program Execution Completed")