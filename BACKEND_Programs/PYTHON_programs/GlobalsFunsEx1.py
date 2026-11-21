#Program for Demonstrating globals()
#In this Program we are Using Different Names for Global and Local Variables
#So that we can access them Directly
#GlobalsFunsEx1.py
a=10
b=20
c=30
d=40  # Here a,b,c,d are called Global Variables
def  operations():
	x=100
	y=200
	z=300
	k=400  # Here x,y,z,k are Called Local variables
	res=x+y+z+k+a+b+c+d
	print("Result=",res)

#Main Program
operations()