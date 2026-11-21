#Program for accepting Two Numerical valus and find their sum
#AnonymousFunEx2.py
sumop=lambda a,b:a+b

#Main Program
print("Type of sumop=",type(sumop))  # <class 'function'>
a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))
res=sumop(a,b)# Anonymous Call
print("Sum({},{})={}".format(a,b,res))

