#Program for Accepting List of Numerical Values and
#Find their sum and avg--without using sum()
#SumAvgEx1.py
n=int(input("Enter How Many Numbers u want to Find sum and avg:"))
if(n<=0):
    print("\t{} is Invalid Input".format(n))
else:
    lst=[] # lst=list()--Create an empty for adding Values
    for i in range(1,n+1):
        val=float(input("Enter {} Value:".format(i)))
        lst.append(val)
    else:
        print("List of Values={}".format(lst)) # [10,20,30,40,50]
        #Logic for Finding Sum
        s=0 # Additive Identity
        for val in lst:
            s=s+val
        else:
            print('Sum({})={}'.format(lst,s))
            #Find average
            print("Average={}".format(s/len(lst)))

