#Program for Extract the Names from Given Text.
#ExtractNamesEx.py
import re
gd="Rossum is the author of python,Ritch is the author of c,Gosling is the author of java and Travis is the author of numpy and Hunter is the author of matplotlib and Kinney is the author of pandas"
sp="[A-Z][a-z]+"
words=re.findall(sp,gd)
print("-------------------------------------------------------------")
for word in words:
	print("\t{}".format(word))
print("-------------------------------------------------------------")
print("Number of Names=",len(re.findall(sp,gd)))
