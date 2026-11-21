#Program for Cal Div of Two Numbers
#DivEx8.py---This Program Defined KVR on 29/08/2026 with all Possible exceptions
#After 5 Years this Code May Go for Maintainence--that a New Programmer ABC--
try:
	print("Program Execution Started")
	a=input("\tEnter First Value:")
	b=input("\tEnter Second Value:")
	#Convert str values into int/float
	x=float(a)  #  exception generated stmt----ValueError
	y=float(b)#  exception generated stmt----ValueError
	z=x/y   #  exception generated stmt----ZeroDivisionError
	s="PYTHON"
	print(s[10])
except ZeroDivisionError:
	print("\tDON'T ENTER ZERO FOR DEN...")
except ValueError:
	print("\tDON'T ALNUMS,STRS AND SYMBOLS")
except IndexError:
	print("\tPLZ CHECK THE INDEX:")
except Exception : # generic except block
	print("\tOOOOOOOPs Some thing Went wrong--try again")
else:
		print("------------------else---------------------------")
		print("\tFirst Value=",x)
		print("\tSecond Value=",y)
		print("\tDiv=",z)
finally:
		print("finally--Program Execution ended")
		print("----------------------------------------------------")


