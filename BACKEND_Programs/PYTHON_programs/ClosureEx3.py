#Program for Demonstrating the Functionality of Closure
#ClosureEx3.py
def   fun1(a): # Outer Function
	print("I am from Outer Function-Val of a:",a)
	def fun2(b):  # Inner Function--Closure
		print("\tI am from Inner Function:")
		c=a+b
		print("\tSum({},{})={}".format(a,b,c))
	return fun2

#Main Program
fn2=fun1(100) # function Call
for i in range(10,101,10):
	fn2(i)