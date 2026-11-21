#program for Reading the Values from Key Board and Display
#ReadValuesEx1.py
n=int(input("Enter How Many Numbers u Have:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    lst=[] # lst=list()--Create an empty for adding Values
    for i in range(1,n+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        print("List of Values={}".format(lst))

