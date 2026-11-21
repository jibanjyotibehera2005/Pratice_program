#Program for Demonstrating globals()
#In this Program we are Using Sames  Names for Both Global and Local Variables
#GlobalsFunsEx2.py
a=10
b=20
c=30
d=40  # Here a,b,c,d are called Global Variables
def  operations():
	a=100
	b=200
	c=300
	d=400  # Here  a,b,c,d are Called Local variables
	res=a+b+c+d+ globals()['a'] + globals()['b'] + globals().get('c') + globals().get('d')
	print("Result=",res)

#Main Program
operations()
