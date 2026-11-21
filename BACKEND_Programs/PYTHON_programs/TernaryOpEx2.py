#program for accepting Two Numerical values
#From Key Board and Find the Biggest among them
#and Check for Equality
#TernaryOpEx2.py
a=float(input("Enter First Number:"))
b=float(input("Enter Second Number:"))
bv=a if a>b else b if b>a else "Both Values are Equal"
print("Max({},{})={}".format(a,b,bv))
