#Program for Cal Square ,  Square  Root and Cube of Single Function Result by using Normal Function
#Non-DecEx1.py
def   getval():  # Defined by KVR
	return 5
def	square():						
	n=getval()
	res=n**2
	print("Square({})={}".format(n,res))
def	squareroot():								
	n=getval()
	res=n**0.5
	print("Squareroot({})={}".format(n,res))
def cube():								
	n=getval()
	res=n**3
	print("Cube({})={}".format(n,res))
#Main Program
square()
squareroot()
cube()
