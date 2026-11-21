#Program for Demonstrating the Need of  Keyword Variable Length Arguments
#PureKeywordVariableLengthArgsEx4.py
def findTotalMarks(sno,sname,cls,city="HYD",**submarks):
	print("-"*50)
	print("\tStudent Number:{}".format(sno))
	print("\tStudent Name:{}".format(sname))
	print("\tStudent Class Name:{}".format(cls))
	print("\tStudent City:{}".format(city))
	print("-"*50)
	print("\tSubject\t\tMarks")
	print("-"*50)
	tot=0
	for subject,marks in submarks.items():
		print("\t{}\t\t{}".format(subject,marks))
		tot=tot+marks
	print("\tTOTAL\t\t{}".format(tot))
	print("-"*50)
#Main Program
findTotalMarks(100,"Mounika","X",Telugu=80,English=88,Hindi=70,Maths=90,Science=80,Social=90)
findTotalMarks(101,"KavyaSree","XII",English=80,Sanskrit=99,Maths=75,Physics=58, Chemistry=55)
findTotalMarks(102,"Harika","B.Tech",OS=50,DBMS=60,NW=50)
findTotalMarks(103,"DT","Politics",Eco=11,PolSc=10,city="USA")
findTotalMarks(103,"PT","Politics",city="RSA",Eco=66,PolSc=80)
