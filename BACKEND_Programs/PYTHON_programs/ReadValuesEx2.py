#program for Reading the Words from Key Board and Display
#ReadValuesEx2.py
n=int(input("Enter How Many Words u Have:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    lst=[] # lst=list()--Create an empty for adding Values
    for i in range(1,n+1):
        val=input("Enter {} Word:".format(i))
        lst.append(val)
    else:
        print("List of Words={}".format(lst))

