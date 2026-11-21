#Function for adding of Two Numbers
# INPUT          :  Taking the INPUT from Function Call-Main Progrm
# PROCESS        :  PROCESS Done in Function Body
# OUTPUT         :  OUTPUT Displayed in Function Body
#ApproachEx3.py
def sumop(k,v):
    r=k+v
    print("\tSum({},{})={}".format(k,v,r))

#Main Program
k=float(input("Enter First Number:"))
v=float(input("Enter Second Number:"))
res=sumop(k,v) # Function Call with INPUT