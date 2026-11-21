#program for accepting Three Numerical values
#From Key Board and Find the Biggest among them
#and Check for Equality
#TernaryOpEx4.py
a=float(input("Enter First Number:"))
b=float(input("Enter Second Number:"))
c=float(input("Enter Third Number:"))
bv=a if b<=a>c else b if a<b>=c else c  if a<=c>b else "All Values are Equal"
print("Max({},{},{})={}".format(a,b,c,bv))
