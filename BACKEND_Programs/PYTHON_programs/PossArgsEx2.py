#Program for Demonstrating the Functionality of Possitional Arguments
#PossArgsEx2.py
def  dispstudinfo(sno,sname,marks):
	print("\t{}\t{}\t{}".format(sno,sname,marks))

#Main Program
print("-"*50)
print("\tSNO\tNAME\tMARKS")
print("-"*50)
dispstudinfo(100,"RS",45.67) # Function Call with  3 Possitonal Arguments
dispstudinfo(200,"TR",65.17) # Function Call with  3 Possitonal Arguments
dispstudinfo(300,"DR",25.57) # Function Call with 3 Possitonal Arguments
dispstudinfo(sname="JH",marks=33.33,sno=400) # Function Call with 3 Arguments--Keyword arguments
dispstudinfo(500,marks=56.78,sname="SS")  # Function Call with 3  Arguments--Keyword arguments
#dispstudinfo(marks=16.78,sname="SR",500)  # SyntaxError--SyntaxError: positional argument follows keyword argument
print("-"*50)