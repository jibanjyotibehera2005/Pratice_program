#Program for accepting List of Values an Sort them in
# Both Adcending and Decending Order
#SortValuesEx1.py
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
        #Sort the Data
        lst.sort()
        print("List of Values in Ascending ={}".format(lst))
        lst.sort(reverse=True) # OR lst.reverse()  OR lst[::-1]
        print("List of Values in Descending ={}".format(lst))