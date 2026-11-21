#Program for Generating Mul Tables for 1 to N where N is +VE Number
#InnerLoopsEx5.py
n=int(input("Enter How Many Mul Tables u want:"))# n=5
if(n<=0):
    print("\t{} is Invalid input".format(n))
else:
    for num in range(1,n+1):#Outer loop Supply the Number
        print("-----------------------------------")
        print("Mul Table for:{}".format(num))
        print("-----------------------------------")
        for i in range(1,11):#Inner loop--generates mul table for outer loop supplied val
            print("\t{} x {}={}".format(num,i,num*i))
        print("-----------------------------------")
    else:
        print("-----------------------------------")
        