#Program for Extract the Words from Given Text
#ExtractWordsEx2.py
import re
gd="Rossum is the author of python,Ritch is the author of c,Gosling is the author of java and Travis is the author of numpy and Hunter is the author of matplotlib and Kinney is the author of pandas"
sp=r"[A-Za-z]+"
words=re.findall(sp,gd)
print("-------------------------------------------------------------")
for word in words:
	print("\t{}".format(word))
print("-------------------------------------------------------------")
print("Number of Words=",len(re.findall(sp,gd)))
