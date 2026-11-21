#Program for accepting List of Values and Find Sum and Average
#SumAvgValuesEx1.py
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

def findsumavg(lst):
    if(len(lst)==0):
        return "List is Empty-Can't Find Sum and Avg"
    else:
        sum=0
        for val in lst:
            sum=sum+val
        return sum,sum/len(lst)

def dispvals(res):
    if(type(res)==str):
        print(res)
    elif(type(res)==tuple):
        print("Sum=",res[0])
        print("Avg=",res[1])

#Main program
lst=readvals() # Function Call
res=findsumavg(lst)# Function Call
dispvals(res)