#Program for Searching the Word 'Python' in Given Data
#RegExpr2.py
import re
gd="Python is an oop lang.Python is also functional Prog lang"
sp="Python"
matres="\tSearch is Successful\n\t'{}' Found {} Time(s)".format(sp,len(re.findall(sp,gd))) if len(re.findall(sp,gd))!=0  else "\tSearch is Un-Successful\n\t'{}' Found {} Time(s)".format(sp,len(re.findall(sp,gd)))
print(matres)
	
