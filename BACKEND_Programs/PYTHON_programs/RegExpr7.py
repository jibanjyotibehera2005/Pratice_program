#Program for Searching  Upper Case Alphabets Only
#RegExpr7.py
import re
gd="aAk4P!bR%9*BmL@7cShCvaT6X"
sp="[A-Z]"
matres=re.finditer(sp,gd)
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
	nuc=nuc+1
print("-"*50)
