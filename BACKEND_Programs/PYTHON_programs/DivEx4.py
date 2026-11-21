#Program for Cal Div of Two Numbers
#DivEx4.py
try:
	print("Program Execution Started")
	a=input("\tEnter First Value:")
	b=input("\tEnter Second Value:")
	#Convert str values into int/float
	x=float(a)  #  exception generated stmt----ValueError
	y=float(b)#  exception generated stmt----ValueError
	z=x/y   #  exception generated stmt----ZeroDivisionError
except ZeroDivisionError as z:
	print("\t",z)
except ValueError as v:
	print("\t",v)
else:
		print("------------------else---------------------------")
		print("\tFirst Value=",x)
		print("\tSecond Value=",y)
		print("\tDiv=",z)
finally:
		print("finally--Program Execution ended")
		print("----------------------------------------------------")


