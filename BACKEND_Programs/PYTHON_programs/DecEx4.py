#Program for Cal Square ,  Square  Root and Cube of Single Function Result by using Decorator
#DecEx4.py--Model-2
def cube( calsqrt ):  # Outer function--Decorator
	def calcube():  # Inner Function
		n,sqv,sqrtv=calsqrt()
		cbv=n**3
		return n,sqv,sqrtv,cbv
	return calcube
def squareroot ( calsqv ):  # Outer function--Decorator
	def calsqrt(): # Inner Function
		n,sqv=calsqv()
		sqrtv=n**0.5
		return n,sqv,sqrtv
	return calsqrt
def square(gv):  # Outer function--Decorator
	def calsquare():  # Inner Function
		n=gv()
		res=n**2
		return n,res
	return calsquare

@cube		# Internally Taken as  cube(squareroot(square(getval)))
@squareroot  #  Internally Taken as   squareroot( square (getval) )
@square			# Internally Taken as   square(getval)
def   getval():  # Defined by KVR
	return float(input("Enter Any Number:"))

#Main Program
n,sqv,sqrtv,cbv=getval() # Normal Function Call
print("Square({})={}".format(n,sqv))
print("SquareRoot({})={}".format(n,sqrtv))
print("Cube({})={}".format(n,cbv))