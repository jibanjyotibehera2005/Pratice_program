#Program for Demonstrating the Functionality of Closure
#ClosureEx1.py
def   fun1(a):
	print("I am from Outer Function:")
	def fun2():
		print("\tI am from Inner Function:")
	return fun2

#Main Program
fn2=fun1(100)
fn2()