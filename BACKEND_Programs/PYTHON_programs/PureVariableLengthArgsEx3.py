#Program for Demonstrating the Concept of Variable Length Arguments
#PureVariableLengthArgsEx3.py
def   disp(sno,sname,marks, *kvr ):# Here *kvr is one of the Variable length Param and whose type <class, tuple>
		print("Student Number:",sno)
		print("Student Name:",sname)
		print("Student Marks:",marks)
		print("Variable Length Values:")
		s=0
		if(len(kvr)!=0):
			for val in kvr:
				print("{}".format(val),end=" ")
				s=s+val
			print("\tSum=",s)
			print()
		else:
			print("empty")
		print("---------------------------------------------------")


#Main Program---Family of Similar Function Calls with Variable  Length Arguments
disp(100,"RS",44.44,10,20,30,40,50) # Function Call-1 with 5 Possitional Args
disp(200,"TR",55.55,10,20,30,40) # Function Call-2 with 4 Possitional Args
disp(300,"JH",22.22,10,20,30) # Function Call-3 with 3 Possitional Args
disp(400,"DR",33.22,10,20) # Function Call-4 with 2 Possitional Args
disp(500,"SS",88.88,10) # Function Call-5 with 1 Possitional Arg
disp(600,"AS",22.78) # Function Call-6 with 0 Possitional Arg


