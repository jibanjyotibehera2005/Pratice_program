#Program for Demonstrating the Functionality of Closure
#ClosureEx4.py
def   fun1(a): # Outer Function
	print("I am from Outer Function-Val of a:",a)
	def fun2(b):  # Inner Function--Closure
		print("\tI am from Inner Function:")
		c=a+b
		print("\tSum({},{})={}".format(a,b,c))
	for i in range(10,101,10):
		fun2(i)	

#Main Program
fun1(100) # function Call
