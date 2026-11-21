#Program for Searching for all except  Upper Case Alphabets
#RegExpr8.py
import re
gd="aAk4P!bR%9*BmL@7cShCvaT6X"
sp="[^A-Z]"
matres=re.finditer(sp,gd)
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)
print("All Values except Upper Case alphabtes=",len(re.findall(sp,gd)))
