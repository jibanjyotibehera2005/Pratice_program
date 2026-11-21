#Program for Searching Zero K OR One K or More Ks
#RegExpr25.py
import re
gd="KVKKVKKKVKV"
sp="K*"
matres=re.finditer(sp,gd)
print("-"*50)
for mat in matres: # Here mat is an objetc of type <class, re.match>
	print("\tStart Index:{}  End Index:{}  Value:{}".format(mat.start(),mat.end(),mat.group()))
print("-"*50)
