#Program for Demonstrating the Functionality of 'global' Keyword
#GlobalKeywordEx1.py
def  increment():
	global a
	a=a+1
def modify1():
	global a
	a=a*2

#Main Program
a=10  # Here 'a' is Called Global Variable
print("Main Program: Value of a before Incrment():",a)    # a=10
increment() # Function Call
print("Main Program: Value of a After Incrment():",a)    # a=11 
modify1()
print("Main Program: Value of a After modify1():",a)    # a=22