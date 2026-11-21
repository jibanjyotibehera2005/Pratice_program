#Program for Cal Square ,  Square  Root and Cube of Single Function Result by using Decorator
#DecEx1.py--Model-1
def   getval():  # Defined by KVR
	return float(input("Enter Any Number:"))
def square(gv):  # Decorator Definition
		print("I am from Square Function--Outer Function-decorator")
		def  calsquare(): # Inner Function
			print("\t I am from calsquare--inner function")
			n=gv()
			res=n**2
			return n,res
		return calsquare

#Main Progran
sqv=square(getval) # Here square() is taking 'getval' function name as argument--square is Called Decorator
n,res=sqv()
print("\tSquare({})={}".format(n,res))
n,res=sqv()
print("\tSquare({})={}".format(n,res))
