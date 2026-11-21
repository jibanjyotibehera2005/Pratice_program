#Program for Searching   Digits
#RegExpr17.py
import re
gd="aAk4P!bR%9*BmL@7cShCvaT6X"
sp=r"\d"
matres=re.finditer(sp,gd)
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)
print("Number of Digits=",len(re.findall(sp,gd)))