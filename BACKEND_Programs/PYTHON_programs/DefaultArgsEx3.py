#Program for Demonstrating the Functionality of Default Arguments
#DefaultArgsEx3.py
def  dispstudinfo(sno,sname,marks,crs="PYTHON",city="HYD"):
	print("\t{}\t{}\t{}\t{}\t{}".format(sno,sname,marks,crs,city))

#Main Program
print("-"*50)
print("\tSNO\tNAME\tMARKS\tCOURSE\tCITY")
print("-"*50)
dispstudinfo(100,"RS",45.67) # Function Call with  3 Possitonal Arguments
dispstudinfo(200,"TR",65.17) # Function Call with  3 Possitonal Arguments
dispstudinfo(300,"DR",25.57) # Function Call with 3 Possitonal Arguments
dispstudinfo(400,"SR",15.57) # Function Call with 3 Possitonal Arguments
dispstudinfo(500,marks=33.22,crs="PYTHON",sname="SS") # Function Call with 1 Possitonal Argument and 3 Keyword arguments
dispstudinfo(600,crs="Java",sname="DT",marks=11.11,city="USA") # Function Call with 4 Possitonal Arguments
dispstudinfo(700,"PT",33.33,city="RSA")
print("-"*50)