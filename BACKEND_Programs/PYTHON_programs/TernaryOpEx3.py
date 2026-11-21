#program for accepting Three Numerical values
#From Key Board and Find the Biggest among them
#and Check for Equality
#TernaryOpEx3.py
a=float(input("Enter First Number:"))
b=float(input("Enter Second Number:"))
c=float(input("Enter Third Number:"))
bv=a if a>=b and a>c else b if b>a and b>=c else c  if c>=a and c>b else "All Values are Equal"
print("Max({},{},{})={}".format(a,b,c,bv))
