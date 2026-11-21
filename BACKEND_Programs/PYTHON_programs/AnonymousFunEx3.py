#Program accepting Two Numerical Value and Find Smallest among them
# and check for Equality
#AnonymousFunEx3.py
small=lambda k,v:k if k<v else v if v<k else "Both Values are Equal"

#Main Program
a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))
sv=small(a,b)  # Anonymous Function Call
print("Small({},{})={}".format(a,b,sv))