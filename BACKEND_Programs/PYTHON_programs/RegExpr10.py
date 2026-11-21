#Program for Searching all  except Lower Case Alphabets
#RegExpr10.py
import re
gd="aAk4P!bR%9*BmL@7cShCvaT6X"
sp="[^a-z]"
matres=re.finditer(sp,gd)
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)

