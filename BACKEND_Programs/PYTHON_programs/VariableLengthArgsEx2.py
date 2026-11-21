#Program for Demonstrating the Concept of Variable Length Arguments
#In This Program,  we have Family of Similar Function Calls and we have corresponding Multiple  Functions Def with same Function Name. This Program will not execute bcoz PVM Performs Interpretation Process and Remembers Only Latest Function Definition  But not all.
#VariableLengthArgsEx2.py
def disp(a,b,c,d,e): # Function def-1
	print(a,b,c,d,e)
def disp(a,b,c,d): # Function def-2
	print(a,b,c,d)
def disp(a,b,c): # Function def-3
	print(a,b,c,)
def disp(a,b): # Function def-4
	print(a,b)
def disp(a): # Function def-5
	print(a)

#Main Program---Family of Similar Function Calls with Variable  Length Arguments
disp(10,20,30,40,50) # Function Call-1 with 5 Possitional Args
disp(10,20,30,40) # Function Call-2 with 4 Possitional Args
disp(10,20,30) # Function Call-3 with 3 Possitional Args
disp(10,20) # Function Call-4 with 2 Possitional Args
disp(10) # Function Call-5 with 1 Possitional Arg


