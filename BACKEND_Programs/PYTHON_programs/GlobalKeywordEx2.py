#Program for Demonstrating the Functionality of 'global' Keyword
#GlobalKeywordEx2.py
def  increment():
	global a,b  # We are accessing Global Variables and Modifying--Mandatory to write global kwd
	a=a+1
	b=b+1
def modify1():
	global a,b  # We are accessing Global Variables and Modifying--Mandatory to write global kwd
	a=a*2
	b=b*2

def accessvals():
	c=a+10   # We are accessing Global Variables and But Not Modifying--optional to write global kwd
	d=b+10   # We are accessing Global Variables and But Not Modifying--optional to write global kwd
	print("\tLocal Var c=",c)
	print("\tLocal Var d=",d)
#Main Program
a,b=10,20  # Here 'a' and 'b' are Called Global Variable
print("Main Program: Before Incrment():a={}  b={}".format(a,b))    # a=10 b=20
increment() # Function Call
print("Main Program: Before Incrment():a={}  b={}".format(a,b))    # a=11 b=21
modify1()
print("Main Program: after modify1():a={}  b={}".format(a,b))    # a=22 b=42
accessvals()
print("Main Program: after accessvals()():a={}  b={}".format(a,b))    # a=22 b=42