#Program for Demonstrating the Functionality of Closure
#ClosureEx2.py
def   fun1(a):
	print("I am from Outer Function:")
	def fun2():
		print("\tI am from Inner Function:")
	fun2()

#Main Program
fun1(100) # function Call
