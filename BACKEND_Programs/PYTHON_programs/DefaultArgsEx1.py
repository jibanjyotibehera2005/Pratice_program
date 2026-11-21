#Program for Demonstrating the Functionality of Default Arguments
#DefaultArgsEx1.py
def  dispstudinfo(sno,sname,marks,crs="PYTHON"):
	print("\t{}\t{}\t{}\t{}".format(sno,sname,marks,crs))

#Main Program
print("-"*50)
print("\tSNO\tNAME\tMARKS\tCOURSE")
print("-"*50)
dispstudinfo(100,"RS",45.67) # Function Call with  3 Possitonal Arguments
dispstudinfo(200,"TR",65.17) # Function Call with  3 Possitonal Arguments
dispstudinfo(300,"DR",25.57) # Function Call with 3 Possitonal Arguments
dispstudinfo(400,"SR",15.57) # Function Call with 3 Possitonal Arguments
print("-"*50)