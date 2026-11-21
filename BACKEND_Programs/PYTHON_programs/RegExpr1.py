#Program for Searching the Word 'Python' in Given Data
#RegExpr1.py
import re
gd="Python is an oop lang.Python is also functional Prog lang"
sp="Python"
matres=re.findall(sp,gd) # here matres is of type <class, list>
if(len(matres)!=0):
	print("\tSearch is Successful")
	print("\t'{}' Found {} Time(s)".format(sp,len(matres)))
else:
	print("\tSearch is Un-Successful")
	print("\t'{}' Found {} Time(s)".format(sp,len(matres)))
