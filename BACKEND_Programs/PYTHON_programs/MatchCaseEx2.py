#program for Implementing Base Conversion Calculator
#MatchCaseEx2.py
bc="""===================================================
	 Base Conversion calculator
===================================================
		1.	Dec to Bin
			Dec to Oct
			Dec to Hex
		2.	Bin to Dec
			Bin to Oct
			Bin to Hex
		3.  Oct to Dec
			Oct to Bin
			Oct to Hex
		4.	Hex to Dec
			Hex to Bin
			Hex to Oct
		5. Exit
==================================================="""
print(bc)
ch=int(input("Enter UR Choice:"))
match(ch):
	case 1:
		dv=int(input("Enter Any Decimal Number System Value:"))
		bv=bin(dv)
		ov=oct(dv)
		hv=hex(dv)
		print("\tGiven Dec Value={}".format(dv))
		print("\tbin({})={}".format(dv,bv))
		print("\tOct({})={}".format(dv,ov))
		print("\tHex({})={}".format(dv,hv))
	case 2:
		bv = input("Enter Any Binary Number System Value Preceded with 0b OR 0B:")
		dv=int(bv,2)
		ov=oct(dv)
		hv=hex(dv)
		print("\tGiven Bin Value={}".format(bv))
		print("\tDec({})={}".format(bv, dv))
		print("\tOct({})={}".format(bv, ov))
		print("\tHex({})={}".format(bv, hv))
	case 3:
		ov = input("Enter Any Octal Number System Value Preceded with 0o OR 0O:")
		dv = int(ov, 8)
		bv = bin(dv)
		hv = hex(dv)
		print("\tGiven Octal Value={}".format(ov))
		print("\tDec({})={}".format(ov, dv))
		print("\tbin({})={}".format(ov, bv))
		print("\tHex({})={}".format(ov, hv))

	case 4:
		hv = input("Enter Any Hexa Dec Number System Value Preceded with 0x OR 0X:")
		dv = int(hv, 16)
		bv = bin(dv)
		ov = oct(dv)
		print("\tGiven Hexa Dec Value={}".format(hv))
		print("\tDec({})={}".format(hv, dv))
		print("\tbin({})={}".format(hv, bv))
		print("\tOct({})={}".format(hv, ov))
	case 5:
		print("Thx for Using This Program")
		exit()
	case _:
		print("UR Selection of Operation is Wrrong")