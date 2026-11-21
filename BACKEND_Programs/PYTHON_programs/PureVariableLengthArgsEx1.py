#Program for Demonstrating the Concept of Variable Length Arguments
#PureVariableLengthArgsEx1.py
def   disp( *kvr   ):# Here *kvr is one of the Variable length Param and whose type <class, tuple>
	print(kvr,type(kvr))

#Main Program---Family of Similar Function Calls with Variable  Length Arguments
disp(10,20,30,40,50) # Function Call-1 with 5 Possitional Args
disp(10,20,30,40) # Function Call-2 with 4 Possitional Args
disp(10,20,30) # Function Call-3 with 3 Possitional Args
disp(10,20) # Function Call-4 with 2 Possitional Args
disp(10) # Function Call-5 with 1 Possitional Arg
disp() # Function Call-6 with 0 Possitional Arg


