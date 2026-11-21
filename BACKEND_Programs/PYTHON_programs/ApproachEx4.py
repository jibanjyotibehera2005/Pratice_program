#Function for adding of Two Numbers
# INPUT          :  Taking the INPUT in Function Body
# PROCESS        :  PROCESS Done in Function Body
# OUTPUT         :  OUTPUT Returned to Function Call-Main Progrm
#ApproachEx4.py
def sumop():
    k=float(input("Enter First Number:"))
    v=float(input("Enter Second Number:"))
    r=k+v
    return k,v,r

#Main Program
k,v,r=sumop() # Fucntion Call with Multi Line assignment
print("\tSum({},{})={}".format(k,v,r))
print("-----------OR-------------------")
res=sumop() # Function Call with Single Line assignment
#Here res is an object of <class, tuple>
print("\tSum({},{})={}".format(res[0],res[1],res[2]))