#Program for accepting List of Values and Find Max / Highest Value
#FindMaxElement.py
n=int(input("Enter How Many Numbers u Have:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    lst=[] # lst=list()--Create an empty for adding Values
    for i in range(1,n+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        print("List of Values={}".format(lst))#lst=[10,2,13,4,14,5]
        #Code for Finding Max Value
        maxval=lst[0]
        for val in lst[1:]:
            if val>maxval:
                maxval=val
        else:
            print("Max({})={}".format(lst,maxval))
