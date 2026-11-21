#Program for Extract the Words from Given Text
#ExtractWordsEx.py
import re
gd="Rossum is the author of python, Ritch is the author of c,Gosling is the author of java and Travis is the author of numpy and Hunter is the author of pandas"
sp=r"[A-Za-z]+"
words=re.finditer(sp,gd)
print("-------------------------------------------------------------")
for word in words:
	print("\t{}".format(word.group()))
print("-------------------------------------------------------------")

