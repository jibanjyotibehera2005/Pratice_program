#Program for Demonstrating the Concept of Variable Length Arguments
#In This Program, we have Different Function Calls with Different Names and we have corresponding Different Function Def. so that Program will execute  Sucessfully. But Every Function Name is an Object and It takes Separate Memory Space.
#Here we have 5 Different Function Names and They take 5 Different Memory spaces. This is One of the Limitation
#VariableLengthArgsEx1.py
def disp1(a,b,c,d,e): # Function def-1
	print(a,b,c,d,e)
def disp2(a,b,c,d): # Function def-2
	print(a,b,c,d)
def disp3(a,b,c): # Function def-3
	print(a,b,c,)
def disp4(a,b): # Function def-4
	print(a,b)
def disp5(a): # Function def-5
	print(a)


#Main Program----Family of Different  Function Calls with Variable  Length Arguments
disp1(10,20,30,40,50) # Function Call-1 with 5 Possitional Args
disp2(10,20,30,40) # Function Call-2 with 4 Possitional Args
disp3(10,20,30) # Function Call-3 with 3 Possitional Args
disp4(10,20) # Function Call-4 with 2 Possitional Args
disp5(10) # Function Call-5 with 1 Possitional Arg


