#Program for Demonstrating globals()
#GlobalsFunsEx3.py
a=10
b=20  # Here a,b are called Global Variables
def  operations():
	d=globals() # here 'd' is an Object of dict
	print("-------------------------------------------------------------------------------")
	print("Programmer-Defined Invisible and Visible Global Variables")
	print("-------------------------------------------------------------------------------")
	for gvn,gvv in d.items():
		print("\t{}-->{}".format(gvn,gvv))
	print("-------------------------------------------------------------------------------")
	print("Programmer-Defined  Visible Global Variables--Way-1")
	print("-------------------------------------------------------------------------------")
	print("Global Variable a=",d.get("a"))
	print("Global Variable b=",d.get("b"))
	print("-------------------------------------------------------------------------------")
	print("Programmer-Defined  Visible Global Variables--Way-2")
	print("-------------------------------------------------------------------------------")
	print("Global Variable a=",d['a'])
	print("Global Variable b=",d["b"])
	print("-------------------------------------------------------------------------------")
	print("Programmer-Defined  Visible Global Variables--Way-3")
	print("-------------------------------------------------------------------------------")
	print("Global Variable a=",globals()['a'])
	print("Global Variable b=",globals()["b"])
	print("-------------------------------------------------------------------------------")
	print("Programmer-Defined  Visible Global Variables--Way-4")
	print("-------------------------------------------------------------------------------")
	print("Global Variable a=",globals().get("a"))
	print("Global Variable b=",globals().get("b"))
	print("-------------------------------------------------------------------------------")

	print("-------------------------------------------------------------------------------")

	
#Main Program
operations()
