#Program for Cal Div of Two Numbers
#DivEx3.py
try:
	print("Program Execution Started")
	a=input("\tEnter First Value:")
	b=input("\tEnter Second Value:")
	#Convert str values into int/float
	x=float(a)  #  exception generated stmt----ValueError
	y=float(b)#  exception generated stmt----ValueError
	z=x/y   #  exception generated stmt----ZeroDivisionError
except (ZeroDivisionError, ValueError):#Multi exception handling block
	print("\tDON'T ENTER ZERO FOR DEN...")
	print("\tDON'T ALNUMS,STRS AND SYMBOLS")
else:
		print("------------------else---------------------------")
		print("\tFirst Value=",x)
		print("\tSecond Value=",y)
		print("\tDiv=",z)
finally:
		print("finally--Program Execution ended")
		print("----------------------------------------------------")


