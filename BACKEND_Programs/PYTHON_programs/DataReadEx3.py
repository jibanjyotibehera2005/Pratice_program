#program for accepting Two Numerical Values and Multiply them
#DataReadEx3.py
a=input("Enter First Value: ")
b=input("Enter Second Value: ")
#Since a,b values are str and convert them in to int/float
x=float(a)
y=float(b)
z=x*y
print("-"*50)
print("\t\tFirst Value={}".format(x))
print("\t\tSecond Value={}".format(y))
print("\t\tMultiplication={}".format(round(z,2)))
print("-"*50)