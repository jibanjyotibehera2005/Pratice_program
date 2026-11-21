#Program for Searching the Word 'Python' and their Indices span(Start Index and End) for all Matches in Given Data
#RegExpr4.py
import re
gd="Python is an oop lang.Python is also functional Prog lang"
sp="kvr"
matres=re.finditer(sp,gd) # here matres is of type <class,callable_iterator>  
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)

