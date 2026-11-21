#Program for accepting List of Values and Find Sum and Average
#SumAvgValuesEx2.py
def readvals():
    print("Enter List of Values (Press @ to Stop):")
    lst=[] # empty list
    while(True):
        vals=input()
        if(vals!="@"):
            lst.append(float(vals))
        else:
            break
    return lst
def findsumavg():
    lst=readvals() #One Function is Calling another Function--Called Function Chaining
    if(len(lst)==0):
        res="List is Empty-Can't Find Sum and Avg"
    else:
        sum=0
        for val in lst:
            sum=sum+val
        res=sum,sum/len(lst)
    dispvals(res)  # #One Function is Calling another Function--Called Function Chaining
def dispvals(res):
    if(type(res)==str):
        print(res)
    elif(type(res)==tuple):
        print("Sum=",res[0])
        print("Avg=",res[1])

#Main program
findsumavg()# Function Call
