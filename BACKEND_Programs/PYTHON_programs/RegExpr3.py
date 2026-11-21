#Program for Searching the Word 'Python' and Index span(Start Index and End) for First Match in Given Data
#RegExpr3.py
import re
gd="Python is an oop lang.Python is also functional Prog lang"
sp="Python"
matres=re.search(sp,gd) # here matres is of type <class,re.match>  or NoneType
if(matres!=None):
	print("\tSearch is Successful")
	print("\tStart Index:{}".format(matres.start()))
	print("\tEnd Index:{}".format(matres.end()))
	print("\tValue:{}".format(matres.group()))
else:
	print("\tSearch is Un-Successful")
	print("\t'{}' Not Found ".format(sp))
