#Function for adding of Two Numbers
# INPUT          :  Taking the INPUT from Function Call-Main Progrm
# PROCESS        :  PROCESS Done in Function Body
# OUTPUT         :  OUTPUT Returned to Function Call-Main Progrm
#ApproachEx1.py
def sumop(k,v): # Here k,v are Called Formal Params
    r=k+v  # here r is Called Local Var
    return r

#Main Program
k=float(input("Enter First Number:"))
v=float(input("Enter Second Number:"))
r=sumop(k,v) # Function Call with INPUT
print("\tSum({},{})={}".format(k,v,r))
