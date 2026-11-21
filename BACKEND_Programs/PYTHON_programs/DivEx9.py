#Program for Cal Div of Two Numbers
#DivEx9.py---Not Recommended to Use
try:
	print("Program Execution Started")
	a=input("\tEnter First Value:")
	b=input("\tEnter Second Value:")
	#Convert str values into int/float
	x=float(a)  #  exception generated stmt----ValueError
	y=float(b)#  exception generated stmt----ValueError
	z=x/y   #  exception generated stmt----ZeroDivisionError
except Exception  as e:  # OR  BaseException as e  ------ Generic except Block
	print("\t",e)
else:
		print("------------------else---------------------------")
		print("\tFirst Value=",x)
		print("\tSecond Value=",y)
		print("\tDiv=",z)
finally:
		print("finally--Program Execution ended")
		print("----------------------------------------------------")


