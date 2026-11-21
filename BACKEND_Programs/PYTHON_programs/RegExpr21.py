#Program for Searching Space Char Only
#RegExpr21.py
import re
gd="aAk 4P!bR%9*BmL @7cShCvaT6X"
sp=r"\s"
matres=re.finditer(sp,gd)
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)
print("Number of Space Chars=",len(re.findall(sp,gd)))