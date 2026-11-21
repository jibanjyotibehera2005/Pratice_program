#Define a Function for adding Two Values
#Approach1.py
def sumop(k,v): # here k,v are Called formal Params
    r=k+v  # here r is called Local Variable
    return r
#Main Program
print("Type of sumop=",type(sumop))
res=sumop(10,20)  # Function Call
print("Sum=",res)
res=sumop(100,200)  # Function Call
print("Sum=",res)
res=sumop(500,300)  # Function Call
print("Sum=",res)


