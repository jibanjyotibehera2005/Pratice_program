#Program for Cal Square ,  Square  Root and Cube of Single Function Result by using Decorator
#DecEx3.py--Model-2
def squareroot ( calsqv ):
	def calsqrt():
		n,sqv=calsqv()
		sqrtv=n**0.5
		return n,sqv,sqrtv
	return calsqrt
def square(gv):
	def calsquare():
		n=gv()
		res=n**2
		return n,res
	return calsquare
@squareroot  #  Internally Taken as   squareroot( square (getval) )
@square			# Internally Taken as   square(getval)
def   getval():  # Defined by KVR
	return float(input("Enter Any Number:"))

#Main Program
n,sqv,sqrtv=getval() # Normal Function Call
print("Square({})={}".format(n,sqv))
print("SquareRoot({})={}".format(n,sqrtv))