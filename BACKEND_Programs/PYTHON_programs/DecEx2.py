#Program for Cal Square ,  Square  Root and Cube of Single Function Result by using Decorator
#DecEx2.py--Model-2
def square(gv):
	def calsquare():
		n=gv()
		res=n**2
		return n,res
	return calsquare

@square			# Internally Taken as   square(getval)
def   getval():  # Defined by KVR
	return float(input("Enter Any Number:"))

#Main Program
n,sqv=getval() # Normal Function Call
print("Square({})={}".format(n,sqv))